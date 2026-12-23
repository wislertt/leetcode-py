def run_stone_game_v(solution_class: type, stone_value: list[int]):
    implementation = solution_class()
    return implementation.stone_game_v(stone_value)


def assert_stone_game_v(result: int, expected: int) -> bool:
    assert result == expected
    return True
