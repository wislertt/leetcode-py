def run_min_characters(solution_class: type, a: str, b: str):
    implementation = solution_class()
    return implementation.min_characters(a, b)


def assert_min_characters(result: int, expected: int) -> bool:
    assert result == expected
    return True
