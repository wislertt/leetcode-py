def run_min_speed_on_time(solution_class: type, dist: list[int], hour: float):
    implementation = solution_class()
    return implementation.min_speed_on_time(dist, hour)


def assert_min_speed_on_time(result: int, expected: int) -> bool:
    assert result == expected
    return True
