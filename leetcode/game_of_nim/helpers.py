def run_nim_game(solution_class: type, piles: list[int]):
    implementation = solution_class()
    return implementation.nim_game(piles)


def assert_nim_game(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
