if __name__ != '__main__':
    import sys, os
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
    import numpy as np
    import torch
    import torch.nn as nn
    import torch.nn.functional as F
    import torch.optim as optim
    from torch.utils.data import Dataset, DataLoader
    from sklearn.model_selection import train_test_split

    class CNNDataset(Dataset):
        def __init__(self, X, Y, transform=None):
            self.X = X
            self.Y = Y
            self.transform = transform

        def __len__(self):
            return len(self.Y)

        def __getitem__(self, idx):
            img = self.X[idx].astype(np.float32) / 255.0
            img = np.expand_dims(img, 0)
            label = int(self.Y[idx])

            if self.transform:
                img = self.transform(img)

            return torch.tensor(img, dtype=torch.float32), torch.tensor(label, dtype=torch.long)
    
    class SymbolCNN(nn.Module):
        def __init__(self, num_classes=20):
            super().__init__()
            self.conv1 = nn.Conv2d(1, 32, kernel_size=3, padding=1)
            self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
            self.conv3 = nn.Conv2d(64, 128, kernel_size=3, padding=1)
            self.pool = nn.MaxPool2d(2,2)
            self.dropout = nn.Dropout(0.25)
            self.fc1 = nn.Linear(128*14*14, 256)
            self.fc2 = nn.Linear(256, num_classes)

        def forward(self, x):
            x = F.relu(self.conv1(x))
            x = F.relu(self.conv2(x))
            x = self.pool(F.relu(self.conv3(x)))
            x = x.view(x.size(0), -1)
            x = F.relu(self.fc1(x))
            x = self.dropout(x)
            x = self.fc2(x)
            return x

    def train(model: SymbolCNN, X, Y, num_epochs=20, last_epoch=0):
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        
        model.to(device)
        
        criterion = nn.CrossEntropyLoss()
        optimizer = optim.Adam(model.parameters(), lr=1e-5)
        
        X_train, X_val, y_train, y_val = train_test_split(X, Y, test_size=0.05, stratify=Y, random_state=42)

        train_dataset = CNNDataset(X_train, y_train)
        val_dataset = CNNDataset(X_val, y_val)

        train_loader = DataLoader(train_dataset, batch_size=128, shuffle=True, num_workers=4)
        val_loader = DataLoader(val_dataset, batch_size=128, shuffle=False, num_workers=4)
        
        print('='*60)
        print('Entering training loop.')
        for epoch in range(num_epochs):
            model.train()
            train_loss = 0
            correct = 0
            total = 0

            for imgs, labels in train_loader:
                imgs, labels = imgs.to(device), labels.to(device)
                optimizer.zero_grad()
                outputs = model(imgs)
                loss = criterion(outputs, labels)
                loss.backward()
                optimizer.step()

                train_loss += loss.item() * imgs.size(0)
                _, predicted = outputs.max(1)
                total += labels.size(0)
                correct += predicted.eq(labels).sum().item()

            train_acc = correct / total
            train_loss /= total

            model.eval()
            val_loss = 0
            correct = 0
            total = 0
            with torch.no_grad():
                for imgs, labels in val_loader:
                    imgs, labels = imgs.to(device), labels.to(device)
                    outputs = model(imgs)
                    loss = criterion(outputs, labels)
                    val_loss += loss.item() * imgs.size(0)
                    _, predicted = outputs.max(1)
                    total += labels.size(0)
                    correct += predicted.eq(labels).sum().item()

            val_acc = correct / total
            val_loss /= total

            print(f'Epoch {epoch+1}/{num_epochs} | Train Loss: {train_loss:.4f}, Acc: {train_acc:.4f} | Val Loss: {val_loss:.4f}, Acc: {val_acc:.4f}')
            
            torch.save(model.state_dict(), os.path.abspath(__file__+f"/../models/epoch_{last_epoch+epoch}.pth"))
        
        return model

    from ml.cnn.dataset.load_dataset import getClasses
    def loadTrainedModel(path=__file__+"/../models/model_best.pth"):
        num_classes = len(getClasses()[0])
        model = SymbolCNN(num_classes)
        model.load_state_dict(torch.load(os.path.abspath(path), map_location="cpu"))
        return model