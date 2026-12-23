def run_largest_magic_square(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.largest_magic_square(grid)


def assert_largest_magic_square(result: int, expected: int) -> bool:
    assert result == expected
    return True
