def run_possible_to_stamp(
    solution_class: type, grid: list[list[int]], stamp_height: int, stamp_width: int
):
    implementation = solution_class()
    return implementation.possible_to_stamp(grid, stamp_height, stamp_width)


def assert_possible_to_stamp(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
