def run_can_convert_string(solution_class: type, s: str, t: str, k: int):
    implementation = solution_class()
    return implementation.can_convert_string(s, t, k)


def assert_can_convert_string(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
