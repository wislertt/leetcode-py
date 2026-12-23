def run_minimum_cost(solution_class: type, n: int, highways: list[list[int]], discounts: int):
    implementation = solution_class()
    return implementation.minimum_cost(n, highways, discounts)


def assert_minimum_cost(result: int, expected: int) -> bool:
    assert result == expected
    return True
