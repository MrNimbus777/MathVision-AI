if __name__ == '__main__':
    import numpy as np
    import torch
    import json
    
    from dataset.load_dataset import *
    from model import *
    
    print(60*'=')
    print('Started training the SymbolCNN model')
    X, Y = loadDataset()
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    classes_path = os.path.join(base_dir, "../classes.json")
    with open(classes_path, "r") as f:
        label_to_index = json.load(f)

    index_to_label = {int(v): k for k, v in label_to_index.items()}
    print(f'Classes: {index_to_label}')

    model = loadTrainedModel()
    model = train(model, X, np.array([label_to_index[y] for y in Y], dtype=np.int64), 20, last_epoch=28)
    
    save_path = os.path.join(base_dir, "../models/ended_train_model.pth")
    torch.save(model.state_dict(), save_path)