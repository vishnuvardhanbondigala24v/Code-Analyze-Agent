import re

def detect_errors(code: str) -> list[str]:
    errors = []
    if not re.search(r";\s*$", code, re.MULTILINE):
        errors.append("Missing semicolon in one or more lines.")
    if "System.out.println" in code and not code.strip().endswith(";"):
        errors.append("Print statement missing semicolon.")
    return errors
