def run_equal_digit_frequency(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.equal_digit_frequency(s)


def assert_equal_digit_frequency(result: int, expected: int) -> bool:
    assert result == expected
    return True
