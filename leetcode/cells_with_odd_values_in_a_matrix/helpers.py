def run_odd_cells(solution_class: type, m: int, n: int, indices: list[list[int]]):
    implementation = solution_class()
    return implementation.odd_cells(m, n, indices)


def assert_odd_cells(result: int, expected: int) -> bool:
    assert result == expected
    return True
