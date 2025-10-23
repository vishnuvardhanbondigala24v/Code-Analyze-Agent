def suggest_fixes(code: str) -> list[str]:
    suggestions = []
    if "main()" not in code:
        suggestions.append("Add main function.")
    return suggestions

def auto_fix(code: str) -> str:
    if "main()" not in code:
        code += "\nint main() { return 0; }"
    return code
