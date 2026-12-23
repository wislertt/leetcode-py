def run_angle_clock(solution_class: type, hour: int, minutes: int):
    implementation = solution_class()
    return implementation.angle_clock(hour, minutes)


def assert_angle_clock(result: float, expected: float) -> bool:
    assert abs(result - expected) <= 1e-5
    return True
