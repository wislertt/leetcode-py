def run_largest_merge(solution_class: type, word1: str, word2: str):
    implementation = solution_class()
    return implementation.largest_merge(word1, word2)


def assert_largest_merge(result: str, expected: str) -> bool:
    assert result == expected
    return True
