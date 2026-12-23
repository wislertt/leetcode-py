def run_unhappy_friends(
    solution_class: type, n: int, preferences: list[list[int]], pairs: list[list[int]]
):
    implementation = solution_class()
    return implementation.unhappy_friends(n, preferences, pairs)


def assert_unhappy_friends(result: int, expected: int) -> bool:
    assert result == expected
    return True
