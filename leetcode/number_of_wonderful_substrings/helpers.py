def run_wonderful_substrings(solution_class: type, word: str):
    implementation = solution_class()
    return implementation.wonderful_substrings(word)


def assert_wonderful_substrings(result: int, expected: int) -> bool:
    assert result == expected
    return True
