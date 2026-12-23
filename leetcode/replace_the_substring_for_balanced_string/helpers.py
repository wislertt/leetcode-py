def run_balanced_string(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.balanced_string(s)


def assert_balanced_string(result: int, expected: int) -> bool:
    assert result == expected
    return True
