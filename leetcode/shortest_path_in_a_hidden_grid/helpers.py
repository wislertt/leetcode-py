from .solution import GridMaster


def run_find_shortest_path(solution_class: type, grid: list[list[int]]):
    master = GridMaster(grid)
    return solution_class().find_shortest_path(master)


def assert_find_shortest_path(result: int, expected: int) -> bool:
    assert result == expected
    return True
