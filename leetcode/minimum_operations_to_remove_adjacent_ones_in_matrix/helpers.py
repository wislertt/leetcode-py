def run_minimum_operations(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.minimum_operations(grid)


def assert_minimum_operations(result: int, expected: int) -> bool:
    assert result == expected
    return True
