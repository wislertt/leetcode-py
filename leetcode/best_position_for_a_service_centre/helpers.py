def run_get_min_dist_sum(solution_class: type, positions: list[list[int]]):
    implementation = solution_class()
    return implementation.get_min_dist_sum(positions)


def assert_get_min_dist_sum(result: float, expected: float) -> bool:
    assert abs(result - expected) <= 1e-5
    return True
