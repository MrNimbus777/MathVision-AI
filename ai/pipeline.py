if __name__ != '__main__':
    import sys, os
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
        
    from ml.cnn.model import *
    from ai.contours import ContoursAgent
    from ai.predictor import SegmentPredictorAgent
    from ai.reader import ReaderAgent
    
    class PipeLine:
        def __init__(self, class_map, model: SymbolCNN = None):
            self.model = model
            if self.model is None:
                self.model = loadTrainedModel()
            self.countourAgent = ContoursAgent()
            self.predictorAgent = SegmentPredictorAgent(model=self.model)
            self.rederAgent = ReaderAgent(class_map=class_map)
        
        def lookAtImage(self, img):
            contours = self.countourAgent.getContours(img=img)
            predictions = [self.predictorAgent.predictSegment(contour, return_max_only=False) for contour in contours]
            math_expression = self.rederAgent.readPredicitions(predictions=predictions, hard=True)
            return math_expression