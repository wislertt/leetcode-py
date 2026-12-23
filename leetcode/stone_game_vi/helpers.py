def run_stone_game_vi(solution_class: type, alice_values: list[int], bob_values: list[int]):
    implementation = solution_class()
    return implementation.stone_game_vi(alice_values, bob_values)


def assert_stone_game_vi(result: int, expected: int) -> bool:
    assert result == expected
    return True
