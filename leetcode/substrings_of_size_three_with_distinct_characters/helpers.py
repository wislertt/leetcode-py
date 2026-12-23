def run_count_good_substrings(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.count_good_substrings(s)


def assert_count_good_substrings(result: int, expected: int) -> bool:
    assert result == expected
    return True
