def run_minimum_distance(solution_class: type, word: str):
    implementation = solution_class()
    return implementation.minimum_distance(word)


def assert_minimum_distance(result: int, expected: int) -> bool:
    assert result == expected
    return True
