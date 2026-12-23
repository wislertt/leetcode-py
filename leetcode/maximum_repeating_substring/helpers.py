def run_max_repeating(solution_class: type, sequence: str, word: str):
    implementation = solution_class()
    return implementation.max_repeating(sequence, word)


def assert_max_repeating(result: int, expected: int) -> bool:
    assert result == expected
    return True
