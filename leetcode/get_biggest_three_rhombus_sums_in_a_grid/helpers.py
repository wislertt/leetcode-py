def run_get_biggest_three(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.get_biggest_three(grid)


def assert_get_biggest_three(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
