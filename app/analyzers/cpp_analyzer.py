import re

def detect_errors(code: str) -> list[str]:
    errors = []
    if "#include" not in code:
        errors.append("Missing #include directive.")
    if "main()" not in code:
        errors.append("Missing main function.")
    return errors
