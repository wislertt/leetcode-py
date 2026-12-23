def run_stone_game_viii(solution_class: type, stones: list[int]):
    implementation = solution_class()
    return implementation.stone_game_viii(stones)


def assert_stone_game_viii(result: int, expected: int) -> bool:
    assert result == expected
    return True
