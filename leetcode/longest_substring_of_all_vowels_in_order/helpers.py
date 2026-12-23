def run_longest_beautiful_substring(solution_class: type, word: str):
    implementation = solution_class()
    return implementation.longest_beautiful_substring(word)


def assert_longest_beautiful_substring(result: int, expected: int) -> bool:
    assert result == expected
    return True
