def run_has_valid_path(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.has_valid_path(grid)


def assert_has_valid_path(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
