def run_check_if_can_break(solution_class: type, s1: str, s2: str):
    implementation = solution_class()
    return implementation.check_if_can_break(s1, s2)


def assert_check_if_can_break(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
