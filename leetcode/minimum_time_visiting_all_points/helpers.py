def run_min_time_to_visit_all_points(solution_class: type, points: list[list[int]]):
    implementation = solution_class()
    return implementation.min_time_to_visit_all_points(points)


def assert_min_time_to_visit_all_points(result: int, expected: int) -> bool:
    assert result == expected
    return True
