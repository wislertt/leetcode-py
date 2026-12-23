def run_largest_altitude(solution_class: type, gain: list[int]):
    implementation = solution_class()
    return implementation.largest_altitude(gain)


def assert_largest_altitude(result: int, expected: int) -> bool:
    assert result == expected
    return True
