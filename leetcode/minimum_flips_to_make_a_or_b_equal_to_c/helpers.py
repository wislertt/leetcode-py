def run_min_flips(solution_class: type, a: int, b: int, c: int):
    implementation = solution_class()
    return implementation.min_flips(a, b, c)


def assert_min_flips(result: int, expected: int) -> bool:
    assert result == expected
    return True
