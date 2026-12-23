def run_smallest_subsequence(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.smallest_subsequence(s)


def assert_smallest_subsequence(result: str, expected: str) -> bool:
    assert result == expected
    return True
