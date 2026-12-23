def run_min_operations_max_profit(
    solution_class: type, customers: list[int], boarding_cost: int, running_cost: int
):
    implementation = solution_class()
    return implementation.min_operations_max_profit(customers, boarding_cost, running_cost)


def assert_min_operations_max_profit(result: int, expected: int) -> bool:
    assert result == expected
    return True
