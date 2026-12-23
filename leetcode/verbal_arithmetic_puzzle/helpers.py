def run_is_solvable(solution_class: type, words: list[str], result: str):
    implementation = solution_class()
    return implementation.is_solvable(words, result)


def assert_is_solvable(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
