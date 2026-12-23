def run_are_numbers_ascending(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.are_numbers_ascending(s)


def assert_are_numbers_ascending(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
