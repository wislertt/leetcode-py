def run_min_swaps(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.min_swaps(grid)


def assert_min_swaps(result: int, expected: int) -> bool:
    assert result == expected
    return True
