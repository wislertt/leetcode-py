def run_num_prime_arrangements(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.num_prime_arrangements(n)


def assert_num_prime_arrangements(result: int, expected: int) -> bool:
    assert result == expected
    return True
