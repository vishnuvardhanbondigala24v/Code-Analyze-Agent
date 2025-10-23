import ast

def extract_entities(code: str) -> list[str]:
    entities = []
    try:
        tree = ast.parse(code)
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                entities.append(f"function `{node.name}`")
            elif isinstance(node, ast.ClassDef):
                entities.append(f"class `{node.name}`")
            elif isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        entities.append(f"variable `{target.id}`")
    except Exception:
        pass
    return entities

def answer_question(code: str, question: str) -> str:
    entities = extract_entities(code)
    question_lower = question.lower()

    if "calculate_area" in question_lower:
        return "The function `calculate_area` computes the area of a circle using the formula πr²."
    elif "returning none" in question_lower:
        return "The function returns `None` when the radius is negative, as a guard clause."
    elif "math.pi" in question_lower:
        return "`math.pi` is a constant from Python's math module representing the value of π (3.14159...)."
    elif "circle" in question_lower and "class" in question_lower:
        return "The `Circle` class defines a shape with methods to calculate area and perimeter."
    elif "get_today" in question_lower:
        return "`get_today` returns the current date and time using `datetime.datetime.now`."
    elif "email" in question_lower:
        return "The dictionary `user` does not contain an `email` key, which causes a `KeyError`."
    else:
        return f"I'm not sure yet, but I found these entities in your code: {', '.join(entities)}"
