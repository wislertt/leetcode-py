def run_nearest_exit(solution_class: type, maze: list[list[str]], entrance: list[int]):
    implementation = solution_class()
    return implementation.nearest_exit(maze, entrance)


def assert_nearest_exit(result: int, expected: int) -> bool:
    assert result == expected
    return True
