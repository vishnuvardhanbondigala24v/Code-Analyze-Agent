def explain(code: str) -> list[str]:
    result = []
    if "#include" in code:
        result.append("Includes standard libraries.")
    if "int main()" in code:
        result.append("Defines the main function.")
    if "std::cout" in code:
        result.append("Prints output using cout.")
    return result
