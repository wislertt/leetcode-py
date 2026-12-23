def run_num_different_integers(solution_class: type, word: str):
    implementation = solution_class()
    return implementation.num_different_integers(word)


def assert_num_different_integers(result: int, expected: int) -> bool:
    assert result == expected
    return True
