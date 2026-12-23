def run_get_descent_periods(solution_class: type, prices: list[int]):
    implementation = solution_class()
    return implementation.get_descent_periods(prices)


def assert_get_descent_periods(result: int, expected: int) -> bool:
    assert result == expected
    return True
