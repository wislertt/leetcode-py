def run_check_overlap(
    solution_class: type,
    radius: int,
    x_center: int,
    y_center: int,
    x1: int,
    y1: int,
    x2: int,
    y2: int,
):
    implementation = solution_class()
    return implementation.check_overlap(radius, x_center, y_center, x1, y1, x2, y2)


def assert_check_overlap(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
