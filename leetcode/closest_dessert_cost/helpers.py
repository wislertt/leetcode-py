def run_closest_cost(
    solution_class: type, base_costs: list[int], topping_costs: list[int], target: int
):
    implementation = solution_class()
    return implementation.closest_cost(base_costs, topping_costs, target)


def assert_closest_cost(result: int, expected: int) -> bool:
    assert result == expected
    return True
