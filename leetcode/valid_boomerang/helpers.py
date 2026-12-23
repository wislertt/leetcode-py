def run_is_boomerang(solution_class: type, points: list[list[int]]):
    implementation = solution_class()
    return implementation.is_boomerang(points)


def assert_is_boomerang(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
