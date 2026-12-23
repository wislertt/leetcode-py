def run_digit_sum(solution_class: type, s: str, k: int):
    implementation = solution_class()
    return implementation.digit_sum(s, k)


def assert_digit_sum(result: str, expected: str) -> bool:
    assert result == expected
    return True
