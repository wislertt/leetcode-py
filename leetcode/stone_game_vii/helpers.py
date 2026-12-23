def run_stone_game_vii(solution_class: type, stones: list[int]):
    implementation = solution_class()
    return implementation.stone_game_vii(stones)


def assert_stone_game_vii(result: int, expected: int) -> bool:
    assert result == expected
    return True
