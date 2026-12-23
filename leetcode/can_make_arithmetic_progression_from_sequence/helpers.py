def run_can_make_arithmetic_progression(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.can_make_arithmetic_progression(arr)


def assert_can_make_arithmetic_progression(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
