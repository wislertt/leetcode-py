def run_min_taps(solution_class: type, n: int, ranges: list[int]):
    implementation = solution_class()
    return implementation.min_taps(n, ranges)


def assert_min_taps(result: int, expected: int) -> bool:
    assert result == expected
    return True
