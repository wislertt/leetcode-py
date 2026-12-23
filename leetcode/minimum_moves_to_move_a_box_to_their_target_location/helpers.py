def run_min_push_box(solution_class: type, grid: list[list[str]]):
    implementation = solution_class()
    return implementation.min_push_box(grid)


def assert_min_push_box(result: int, expected: int) -> bool:
    assert result == expected
    return True
