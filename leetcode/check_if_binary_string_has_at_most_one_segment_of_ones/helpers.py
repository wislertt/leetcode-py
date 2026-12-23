def run_check_ones_segment(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.check_ones_segment(s)


def assert_check_ones_segment(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
