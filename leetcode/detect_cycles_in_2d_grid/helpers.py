def run_contains_cycle(solution_class: type, grid: list[list[str]]):
    implementation = solution_class()
    return implementation.contains_cycle(grid)


def assert_contains_cycle(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
