def run_minimum_time(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.minimum_time(s)


def assert_minimum_time(result: int, expected: int) -> bool:
    assert result == expected
    return True
