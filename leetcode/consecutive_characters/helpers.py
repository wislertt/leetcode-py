def run_max_power(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.max_power(s)


def assert_max_power(result: int, expected: int) -> bool:
    assert result == expected
    return True
