def run_find_min_fibonacci_numbers(solution_class: type, k: int):
    implementation = solution_class()
    return implementation.find_min_fibonacci_numbers(k)


def assert_find_min_fibonacci_numbers(result: int, expected: int) -> bool:
    assert result == expected
    return True
