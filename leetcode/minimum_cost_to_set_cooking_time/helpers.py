def run_min_cost_set_time(
    solution_class: type, start_at: int, move_cost: int, push_cost: int, target_seconds: int
):
    implementation = solution_class()
    return implementation.min_cost_set_time(start_at, move_cost, push_cost, target_seconds)


def assert_min_cost_set_time(result: int, expected: int) -> bool:
    assert result == expected
    return True
