from app.detect_language import detect_language
from app.analyzers import python_analyzer, java_analyzer, cpp_analyzer
from app.explainer import python_explainer, java_explainer, cpp_explainer
from app.fixer import python_fixer, java_fixer, cpp_fixer

def run_codefixer(code: str):
    lang = detect_language(code)
    print(f"🔍 Detected language: {lang}")

    if lang == "python":
        errors = python_analyzer.detect_errors(code)
        explanation = python_explainer.explain(code)
        suggestions = python_fixer.suggest_fixes(code)
        fixed = python_fixer.auto_fix(code)
    elif lang == "java":
        errors = java_analyzer.detect_errors(code)
        explanation = java_explainer.explain(code)
        suggestions = java_fixer.suggest_fixes(code)
        fixed = java_fixer.auto_fix(code)
    elif lang == "cpp":
        errors = cpp_analyzer.detect_errors(code)
        explanation = cpp_explainer.explain(code)
        suggestions = cpp_fixer.suggest_fixes(code)
        fixed = cpp_fixer.auto_fix(code)
    else:
        print("❌ Unsupported language.")
        return

    print("\n⚠️ Errors:")
    for e in errors: print("-", e)

    print("\n📘 Explanation:")
    for e in explanation: print("-", e)

    print("\n💡 Suggestions:")
    for s in suggestions: print("-", s)

    print("\n✅ Fixed Code:\n", fixed)

if __name__ == "__main__":
    user_code = input("Paste your code:\n")
    run_codefixer(user_code)
