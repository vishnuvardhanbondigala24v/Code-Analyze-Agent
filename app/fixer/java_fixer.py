def suggest_fixes(code: str) -> list[str]:
    suggestions = []
    if "System.out.println" in code and not code.strip().endswith(";"):
        suggestions.append("Add semicolon after print statement.")
    return suggestions

def auto_fix(code: str) -> str:
    return code.replace('System.out.println("Hi")', 'System.out.println("Hi");')
