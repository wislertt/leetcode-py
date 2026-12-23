def run_visible_points(
    solution_class: type, points: list[list[int]], angle: int, location: list[int]
):
    implementation = solution_class()
    return implementation.visible_points(points, angle, location)


def assert_visible_points(result: int, expected: int) -> bool:
    assert result == expected
    return True
