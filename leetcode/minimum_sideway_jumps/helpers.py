def run_min_side_jumps(solution_class: type, obstacles: list[int]):
    implementation = solution_class()
    return implementation.min_side_jumps(obstacles)


def assert_min_side_jumps(result: int, expected: int) -> bool:
    assert result == expected
    return True
