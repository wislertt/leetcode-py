def run_min_score_triangulation(solution_class: type, values: list[int]):
    implementation = solution_class()
    return implementation.min_score_triangulation(values)


def assert_min_score_triangulation(result: int, expected: int) -> bool:
    assert result == expected
    return True
