def run_maximum_wealth(solution_class: type, accounts: list[list[int]]):
    implementation = solution_class()
    return implementation.maximum_wealth(accounts)


def assert_maximum_wealth(result: int, expected: int) -> bool:
    assert result == expected
    return True
