def run_check_zero_ones(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.check_zero_ones(s)


def assert_check_zero_ones(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
