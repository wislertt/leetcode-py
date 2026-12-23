def run_is_same_after_reversals(solution_class: type, num: int):
    implementation = solution_class()
    return implementation.is_same_after_reversals(num)


def assert_is_same_after_reversals(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
