def run_get_number_of_backlog_orders(solution_class: type, orders: list[list[int]]):
    implementation = solution_class()
    return implementation.get_number_of_backlog_orders(orders)


def assert_get_number_of_backlog_orders(result: int, expected: int) -> bool:
    assert result == expected
    return True
