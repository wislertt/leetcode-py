def run_equal_count_substrings(solution_class: type, s: str, count: int):
    implementation = solution_class()
    return implementation.equal_count_substrings(s, count)


def assert_equal_count_substrings(result: int, expected: int) -> bool:
    assert result == expected
    return True
