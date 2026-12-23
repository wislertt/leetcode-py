def run_shortest_path(solution_class: type, grid: list[list[int]], k: int):
    implementation = solution_class()
    return implementation.shortest_path(grid, k)


def assert_shortest_path(result: int, expected: int) -> bool:
    assert result == expected
    return True
