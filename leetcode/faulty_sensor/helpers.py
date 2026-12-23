def run_bad_sensor(solution_class: type, sensor1: list[int], sensor2: list[int]):
    implementation = solution_class()
    return implementation.bad_sensor(sensor1, sensor2)


def assert_bad_sensor(result: int, expected: int) -> bool:
    assert result == expected
    return True
