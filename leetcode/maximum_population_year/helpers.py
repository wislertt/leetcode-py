def run_maximum_population(solution_class: type, logs: list[list[int]]):
    implementation = solution_class()
    return implementation.maximum_population(logs)


def assert_maximum_population(result: int, expected: int) -> bool:
    assert result == expected
    return True
