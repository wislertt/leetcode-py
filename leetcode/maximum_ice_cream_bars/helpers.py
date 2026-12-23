def run_max_ice_cream(solution_class: type, costs: list[int], coins: int):
    implementation = solution_class()
    return implementation.max_ice_cream(costs, coins)


def assert_max_ice_cream(result: int, expected: int) -> bool:
    assert result == expected
    return True
