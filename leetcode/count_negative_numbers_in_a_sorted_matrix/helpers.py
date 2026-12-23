def run_count_negatives(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.count_negatives(grid)


def assert_count_negatives(result: int, expected: int) -> bool:
    assert result == expected
    return True
