def run_count_points(solution_class: type, points: list[list[int]], queries: list[list[int]]):
    implementation = solution_class()
    return implementation.count_points(points, queries)


def assert_count_points(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
