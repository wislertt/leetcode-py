def run_earliest_and_latest(solution_class: type, n: int, first_player: int, second_player: int):
    implementation = solution_class()
    return implementation.earliest_and_latest(n, first_player, second_player)


def assert_earliest_and_latest(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
