def run_check_straight_line(solution_class: type, coordinates: list[list[int]]):
    implementation = solution_class()
    return implementation.check_straight_line(coordinates)


def assert_check_straight_line(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
