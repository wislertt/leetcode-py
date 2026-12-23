def run_remove_ones(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.remove_ones(grid)


def assert_remove_ones(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
