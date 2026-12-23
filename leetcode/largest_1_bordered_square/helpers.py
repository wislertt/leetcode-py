def run_largest_1_bordered_square(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.largest_1_bordered_square(grid)


def assert_largest_1_bordered_square(result: int, expected: int) -> bool:
    assert result == expected
    return True
