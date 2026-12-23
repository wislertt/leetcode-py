def run_get_maximum_consecutive(solution_class: type, coins: list[int]):
    implementation = solution_class()
    return implementation.get_maximum_consecutive(coins)


def assert_get_maximum_consecutive(result: int, expected: int) -> bool:
    assert result == expected
    return True
