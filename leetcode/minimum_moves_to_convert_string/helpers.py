def run_minimum_moves(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.minimum_moves(s)


def assert_minimum_moves(result: int, expected: int) -> bool:
    assert result == expected
    return True
