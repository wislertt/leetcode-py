def run_count_pyramids(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.count_pyramids(grid)


def assert_count_pyramids(result: int, expected: int) -> bool:
    assert result == expected
    return True
