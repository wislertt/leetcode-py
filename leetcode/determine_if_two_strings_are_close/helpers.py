def run_close_strings(solution_class: type, word1: str, word2: str):
    implementation = solution_class()
    return implementation.close_strings(word1, word2)


def assert_close_strings(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
