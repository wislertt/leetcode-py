def run_find_ocurrences(solution_class: type, text: str, first: str, second: str):
    implementation = solution_class()
    return implementation.find_ocurrences(text, first, second)


def assert_find_ocurrences(result: list[str], expected: list[str]) -> bool:
    assert result == expected
    return True
