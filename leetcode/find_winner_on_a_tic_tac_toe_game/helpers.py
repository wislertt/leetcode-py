def run_tictactoe(solution_class: type, moves: list[list[int]]):
    implementation = solution_class()
    return implementation.tictactoe(moves)


def assert_tictactoe(result: str, expected: str) -> bool:
    assert result == expected
    return True
