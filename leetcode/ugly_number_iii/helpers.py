def run_nth_ugly_number(solution_class: type, n: int, a: int, b: int, c: int):
    implementation = solution_class()
    return implementation.nth_ugly_number(n, a, b, c)


def assert_nth_ugly_number(result: int, expected: int) -> bool:
    assert result == expected
    return True
