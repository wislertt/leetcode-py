def run_longest_nice_substring(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.longest_nice_substring(s)


def assert_longest_nice_substring(result: str, expected: str) -> bool:
    assert result == expected
    return True
