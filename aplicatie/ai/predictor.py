if __name__ != '__main__':
    import sys, os
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
    
    from ml.cnn.model import SymbolCNN
    
    import torch
    import cv2
    
    class SegmentPredictorAgent:
        def __init__(self, model: SymbolCNN):
            self.model = model
            self.model.eval()
            
        def predictSegment(self, img_segment, return_max_only=True):
            if not return_max_only: return SegmentPredictorAgent.predict(self.model, SegmentPredictorAgent.load_image_as_tensor(img_segment))
            return next(iter(SegmentPredictorAgent.predict(self.model, SegmentPredictorAgent.load_image_as_tensor(img_segment))))
        
        def load_image_as_tensor(img, img_size=(28,28)):
            if len(img.shape) == 3 and img.shape[2] == 3:
                img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            img = cv2.resize(img, img_size)
            img = img / 255.0
            x_tensor = torch.tensor(img, dtype=torch.float32).unsqueeze(0).unsqueeze(0)
            return x_tensor

        def predict(model: SymbolCNN, x_tensor):
            with torch.no_grad():
                logits = model(x_tensor)
                probs = torch.nn.functional.softmax(logits, dim=1)[0]
            sorted_indices = torch.argsort(probs, descending=True)
            return {
                int(idx): float(probs[idx])
                for idx in sorted_indices
            }