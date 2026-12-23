def run_divide_string(solution_class: type, s: str, k: int, fill: str):
    implementation = solution_class()
    return implementation.divide_string(s, k, fill)


def assert_divide_string(result: list[str], expected: list[str]) -> bool:
    assert result == expected
    return True
