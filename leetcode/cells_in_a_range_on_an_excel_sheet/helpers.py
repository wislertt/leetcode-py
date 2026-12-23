def run_cells_in_range(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.cells_in_range(s)


def assert_cells_in_range(result: list[str], expected: list[str]) -> bool:
    assert result == expected
    return True
