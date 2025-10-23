import ast

def explain(code: str) -> list[str]:
    tree = ast.parse(code)
    result = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            result.append(f"Function `{node.name}` at line {node.lineno}")
        elif isinstance(node, ast.ClassDef):
            result.append(f"Class `{node.name}` at line {node.lineno}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                result.append(f"Imports `{alias.name}`")
    return result
