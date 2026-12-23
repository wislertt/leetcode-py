def run_minimum_finish_time(
    solution_class: type, tires: list[list[int]], change_time: int, num_laps: int
):
    implementation = solution_class()
    return implementation.minimum_finish_time(tires, change_time, num_laps)


def assert_minimum_finish_time(result: int, expected: int) -> bool:
    assert result == expected
    return True
