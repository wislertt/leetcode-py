def run_display_table(solution_class: type, orders: list[list[str]]):
    implementation = solution_class()
    return implementation.display_table(orders)


def assert_display_table(result: list[list[str]], expected: list[list[str]]) -> bool:
    assert result == expected
    return True
