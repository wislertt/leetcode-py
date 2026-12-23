def run_winner_square_game(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.winner_square_game(n)


def assert_winner_square_game(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
