def run_min_cost(
    solution_class: type,
    start_pos: list[int],
    home_pos: list[int],
    row_costs: list[int],
    col_costs: list[int],
):
    implementation = solution_class()
    return implementation.min_cost(start_pos, home_pos, row_costs, col_costs)


def assert_min_cost(result: int, expected: int) -> bool:
    assert result == expected
    return True
