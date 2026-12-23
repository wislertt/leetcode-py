def run_longest_prefix(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.longest_prefix(s)


def assert_longest_prefix(result: str, expected: str) -> bool:
    assert result == expected
    return True
