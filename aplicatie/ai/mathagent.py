if __name__ != '__main__':
    import ast
    import operator

    class MathAgent:
        def __init__(self):
            self.operators = {
                ast.Add: operator.add,
                ast.Sub: operator.sub,
                ast.Mult: operator.mul,
                ast.Div: operator.truediv,
                ast.Pow: operator.pow,
                ast.Mod: operator.mod,
                ast.USub: operator.neg
            }
        
        def is_valid_expression(self, expr):
            expr = expr.replace(' ', '')
            
            allowed_chars = "0123456789+-*/()."
            if any(c not in allowed_chars for c in expr):
                return False
            
            try:
                node = ast.parse(expr, mode='eval').body
                return self._is_valid_ast(node)
            except Exception:
                return False

        def _is_valid_ast(self, node):
            if isinstance(node, ast.Num):
                return True
            elif isinstance(node, ast.BinOp):
                return (
                    type(node.op) in self.operators and
                    self._is_valid_ast(node.left) and
                    self._is_valid_ast(node.right)
                )
            elif isinstance(node, ast.UnaryOp):
                return type(node.op) in self.operators and self._is_valid_ast(node.operand)
            else:
                return False

        def evaluate_expr(self, expr):
            if not self.is_valid_expression(expr):
                return 'NaN'
            node = ast.parse(expr, mode='eval').body

            def _eval(node):
                if isinstance(node, ast.Num):
                    return node.n
                elif isinstance(node, ast.BinOp):
                    return self.operators[type(node.op)](_eval(node.left), _eval(node.right))
                elif isinstance(node, ast.UnaryOp):
                    return self.operators[type(node.op)](_eval(node.operand))
            
            return _eval(node)