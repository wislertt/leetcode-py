def run_minimum_moves(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.minimum_moves(grid)


def assert_minimum_moves(result: int, expected: int) -> bool:
    assert result == expected
    return True
