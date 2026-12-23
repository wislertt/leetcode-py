def run_all_cells_dist_order(
    solution_class: type, rows: int, cols: int, r_center: int, c_center: int
):
    implementation = solution_class()
    return implementation.all_cells_dist_order(rows, cols, r_center, c_center)


def assert_all_cells_dist_order(
    result: list[list[int]], expected: list[list[int]], r_center: int, c_center: int
) -> bool:
    # Cells at the same distance may come in any order
    distances = [abs(r - r_center) + abs(c - c_center) for r, c in result]
    assert distances == sorted(distances)
    assert sorted(result) == sorted(expected)
    return True
