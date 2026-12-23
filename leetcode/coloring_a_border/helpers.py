def run_color_border(solution_class: type, grid: list[list[int]], row: int, col: int, color: int):
    implementation = solution_class()
    return implementation.color_border(grid, row, col, color)


def assert_color_border(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert result == expected
    return True
