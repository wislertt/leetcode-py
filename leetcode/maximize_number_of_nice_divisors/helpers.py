def run_max_nice_divisors(solution_class: type, prime_factors: int):
    implementation = solution_class()
    return implementation.max_nice_divisors(prime_factors)


def assert_max_nice_divisors(result: int, expected: int) -> bool:
    assert result == expected
    return True
