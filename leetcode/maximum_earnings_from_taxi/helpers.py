def run_max_taxi_earnings(solution_class: type, n: int, rides: list[list[int]]):
    implementation = solution_class()
    return implementation.max_taxi_earnings(n, rides)


def assert_max_taxi_earnings(result: int, expected: int) -> bool:
    assert result == expected
    return True
