def run_longest_subsequence_repeated_k(solution_class: type, s: str, k: int):
    implementation = solution_class()
    return implementation.longest_subsequence_repeated_k(s, k)


def assert_longest_subsequence_repeated_k(result: str, expected: str) -> bool:
    assert result == expected
    return True
