def run_smallest_subsequence(solution_class: type, s: str, k: int, letter: str, repetition: int):
    implementation = solution_class()
    return implementation.smallest_subsequence(s, k, letter, repetition)


def assert_smallest_subsequence(result: str, expected: str) -> bool:
    assert result == expected
    return True
