def run_minimum_cost(solution_class: type, sentence: str, k: int):
    implementation = solution_class()
    return implementation.minimum_cost(sentence, k)


def assert_minimum_cost(result: int, expected: int) -> bool:
    assert result == expected
    return True
