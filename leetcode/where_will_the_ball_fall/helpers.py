def run_find_ball(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.find_ball(grid)


def assert_find_ball(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
