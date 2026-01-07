if __name__ != '__main__':
    class ReaderAgent:
        def __init__(self, class_map):
            self.class_map = class_map
            self.id_map = {int(v): k for k,v in class_map.items()}
            self.true_sym_map = self.id_map
            self.true_sym_map[self.class_map['mul_dot']] = '*'
            self.true_sym_map[self.class_map['mul_x']] = '*'
            self.true_sym_map[self.class_map['slash']] = '/'
            self.true_sym_map[self.class_map[',']] = '.'
        
        def getId(self, clazz: str):
            return self.class_map[clazz]
        
        def getTrueSym(self, id: int):
            return self.true_sym_map[id]
        
        def readPredicitions(self, predictions, hard=True):
            exp = ''
            if hard:
                try:
                    for pred in predictions:
                        exp = exp + self.getTrueSym(next(iter(pred)))
                    return exp
                except:
                    for pred in predictions:
                        exp = exp + self.getTrueSym(pred)
                    return exp
            for pred in predictions:
                #... To work at ...
                return self.readPredicitions(predictions, hard=True)