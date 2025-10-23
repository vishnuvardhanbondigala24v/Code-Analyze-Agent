def suggest_fixes(code: str) -> list[str]:
    suggestions = []
    if "print(" in code:
        suggestions.append("Use logging instead of print for production.")
    if "except:" in code:
        suggestions.append("Avoid bare except; catch specific exceptions.")
    return suggestions

def auto_fix(code: str) -> str:
    lines = code.splitlines()
    fixed_lines = []
    for line in lines:
        stripped = line.strip()
        if (
            (stripped.startswith(("def ", "if ", "for ", "while ", "elif ", "else", "try", "except", "with")))
            and not stripped.endswith(":")
        ):
            fixed_lines.append(line + ":")
        else:
            fixed_lines.append(line)
    return "\n".join(fixed_lines)
