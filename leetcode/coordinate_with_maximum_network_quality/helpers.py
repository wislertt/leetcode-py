def run_best_coordinate(solution_class: type, towers: list[list[int]], radius: int):
    implementation = solution_class()
    return implementation.best_coordinate(towers, radius)


def assert_best_coordinate(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
