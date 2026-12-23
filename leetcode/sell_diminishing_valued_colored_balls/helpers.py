def run_max_profit(solution_class: type, inventory: list[int], orders: int):
    implementation = solution_class()
    return implementation.max_profit(inventory, orders)


def assert_max_profit(result: int, expected: int) -> bool:
    assert result == expected
    return True
