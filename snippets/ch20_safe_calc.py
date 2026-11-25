import ast
import operator
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul}
def calculate(text):
    node = ast.parse(text, mode="eval").body
    if type(node) is not ast.BinOp or type(node.op) not in OPS:
        raise ValueError("only two-number +, -, * expressions are allowed")
    if not all(type(n) is ast.Constant and type(n.value) is int for n in (node.left, node.right)):
        raise ValueError("integers only")
    return OPS[type(node.op)](node.left.value, node.right.value)
for expression in ("12+5", "__import__('os')"):
    try:
        print(f"{expression}={calculate(expression)}")
    except (ValueError, SyntaxError) as error:
        print(f"rejected: {type(error).__name__}")
