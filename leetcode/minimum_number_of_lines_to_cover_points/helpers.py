def run_minimum_lines(solution_class: type, points: list[list[int]]):
    implementation = solution_class()
    return implementation.minimum_lines(points)


def assert_minimum_lines(result: int, expected: int) -> bool:
    assert result == expected
    return True
