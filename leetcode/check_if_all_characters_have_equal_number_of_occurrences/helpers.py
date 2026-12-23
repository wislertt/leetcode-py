def run_are_occurrences_equal(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.are_occurrences_equal(s)


def assert_are_occurrences_equal(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
