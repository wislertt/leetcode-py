def run_min_cost(
    solution_class: type, houses: list[int], cost: list[list[int]], m: int, n: int, target: int
):
    implementation = solution_class()
    return implementation.min_cost(houses, cost, m, n, target)


def assert_min_cost(result: int, expected: int) -> bool:
    assert result == expected
    return True
