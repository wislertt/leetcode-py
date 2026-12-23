from .solution import GridMaster


def run_find_shortest_path(
    solution_class: type, grid: list[list[int]], r1: int, c1: int, r2: int, c2: int
):
    master = GridMaster(grid, r1, c1, r2, c2)
    return solution_class().find_shortest_path(master)


def assert_find_shortest_path(result: int, expected: int) -> bool:
    assert result == expected
    return True
