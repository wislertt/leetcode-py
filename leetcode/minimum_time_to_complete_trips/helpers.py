def run_minimum_time(solution_class: type, time: list[int], total_trips: int):
    implementation = solution_class()
    return implementation.minimum_time(time, total_trips)


def assert_minimum_time(result: int, expected: int) -> bool:
    assert result == expected
    return True
