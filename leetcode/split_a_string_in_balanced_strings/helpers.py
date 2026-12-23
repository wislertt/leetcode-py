def run_balanced_string_split(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.balanced_string_split(s)


def assert_balanced_string_split(result: int, expected: int) -> bool:
    assert result == expected
    return True
