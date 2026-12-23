def run_longest_repeating_substring(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.longest_repeating_substring(s)


def assert_longest_repeating_substring(result: int, expected: int) -> bool:
    assert result == expected
    return True
