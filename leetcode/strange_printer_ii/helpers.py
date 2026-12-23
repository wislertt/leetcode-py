def run_is_printable(solution_class: type, target_grid: list[list[int]]):
    implementation = solution_class()
    return implementation.is_printable(target_grid)


def assert_is_printable(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
