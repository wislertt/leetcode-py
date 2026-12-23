def run_rotate_grid(solution_class: type, grid: list[list[int]], k: int):
    implementation = solution_class()
    return implementation.rotate_grid(grid, k)


def assert_rotate_grid(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert result == expected
    return True
