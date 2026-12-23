def run_min_moves(solution_class: type, target: int, max_doubles: int):
    implementation = solution_class()
    return implementation.min_moves(target, max_doubles)


def assert_min_moves(result: int, expected: int) -> bool:
    assert result == expected
    return True
