def run_nearest_valid_point(solution_class: type, x: int, y: int, points: list[list[int]]):
    implementation = solution_class()
    return implementation.nearest_valid_point(x, y, points)


def assert_nearest_valid_point(result: int, expected: int) -> bool:
    assert result == expected
    return True
