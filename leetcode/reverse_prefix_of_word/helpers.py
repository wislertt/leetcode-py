def run_reverse_prefix(solution_class: type, word: str, ch: str):
    implementation = solution_class()
    return implementation.reverse_prefix(word, ch)


def assert_reverse_prefix(result: str, expected: str) -> bool:
    assert result == expected
    return True
