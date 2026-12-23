def run_min_cost_to_move_chips(solution_class: type, position: list[int]):
    implementation = solution_class()
    return implementation.min_cost_to_move_chips(position)


def assert_min_cost_to_move_chips(result: int, expected: int) -> bool:
    assert result == expected
    return True
