def detect_language(code: str) -> str:
    if "import " in code or "def " in code or "print(" in code:
        return "python"
    elif "public class" in code or "System.out.println" in code:
        return "java"
    elif "#include" in code or "std::" in code or "int main()" in code:
        return "cpp"
    return "unknown"
