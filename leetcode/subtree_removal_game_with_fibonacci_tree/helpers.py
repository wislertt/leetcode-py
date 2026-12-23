def run_find_game_winner(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.find_game_winner(n)


def assert_find_game_winner(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
