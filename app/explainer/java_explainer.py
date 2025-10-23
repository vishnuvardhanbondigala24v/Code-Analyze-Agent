import re

def explain(code: str) -> list[str]:
    result = []
    if "public class" in code:
        result.append("Defines a public class.")
    if "public static void main" in code:
        result.append("Defines the main method.")
    if "System.out.println" in code:
        result.append("Prints output to console.")
    return result
