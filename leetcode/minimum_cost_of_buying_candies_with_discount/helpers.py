def run_minimum_cost(solution_class: type, cost: list[int]):
    implementation = solution_class()
    return implementation.minimum_cost(cost)


def assert_minimum_cost(result: int, expected: int) -> bool:
    assert result == expected
    return True
