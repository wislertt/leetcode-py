def run_stone_game_ix(solution_class: type, stones: list[int]):
    implementation = solution_class()
    return implementation.stone_game_ix(stones)


def assert_stone_game_ix(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
