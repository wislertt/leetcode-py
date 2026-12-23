def run_count_points(solution_class: type, rings: str):
    implementation = solution_class()
    return implementation.count_points(rings)


def assert_count_points(result: int, expected: int) -> bool:
    assert result == expected
    return True
