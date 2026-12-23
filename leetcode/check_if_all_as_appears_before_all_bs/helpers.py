def run_check_string(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.check_string(s)


def assert_check_string(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
