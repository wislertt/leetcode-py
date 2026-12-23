def run_latest_day_to_cross(solution_class: type, row: int, col: int, cells: list[list[int]]):
    implementation = solution_class()
    return implementation.latest_day_to_cross(row, col, cells)


def assert_latest_day_to_cross(result: int, expected: int) -> bool:
    assert result == expected
    return True
