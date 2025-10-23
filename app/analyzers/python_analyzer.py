import ast
import traceback

def detect_errors(code: str) -> list[str]:
    errors = []

    # Step 1: Syntax check
    try:
        ast.parse(code)
    except SyntaxError as e:
        errors.append(f"SyntaxError: {e.msg} at line {e.lineno}, column {e.offset}")
        # Continue to runtime simulation with fixed code if possible
        return errors

    # Step 2: Runtime simulation
    try:
        exec(code, {"__builtins__": __builtins__})
    except Exception as e:
        tb = traceback.format_exc().splitlines()
        last_line = tb[-1] if tb else str(e)
        errors.append(f"{type(e).__name__}: {last_line}")

    return errors
