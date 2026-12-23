def run_num_points(solution_class: type, darts: list[list[int]], r: int):
    implementation = solution_class()
    return implementation.num_points(darts, r)


def assert_num_points(result: int, expected: int) -> bool:
    assert result == expected
    return True
