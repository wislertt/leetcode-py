def run_digits_count(solution_class: type, d: int, low: int, high: int):
    implementation = solution_class()
    return implementation.digits_count(d, low, high)


def assert_digits_count(result: int, expected: int) -> bool:
    assert result == expected
    return True
