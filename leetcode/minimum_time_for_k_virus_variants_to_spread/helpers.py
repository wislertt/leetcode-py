def run_min_days_k_variants(solution_class: type, points: list[list[int]], k: int):
    implementation = solution_class()
    return implementation.min_days_k_variants(points, k)


def assert_min_days_k_variants(result: int, expected: int) -> bool:
    assert result == expected
    return True
