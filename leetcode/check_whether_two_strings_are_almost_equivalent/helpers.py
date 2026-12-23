def run_check_almost_equivalent(solution_class: type, word1: str, word2: str):
    implementation = solution_class()
    return implementation.check_almost_equivalent(word1, word2)


def assert_check_almost_equivalent(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
