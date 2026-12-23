def run_evaluate(solution_class: type, s: str, knowledge: list[list[str]]):
    implementation = solution_class()
    return implementation.evaluate(s, knowledge)


def assert_evaluate(result: str, expected: str) -> bool:
    assert result == expected
    return True
