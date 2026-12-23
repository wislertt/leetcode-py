def run_minimum_jumps(solution_class: type, forbidden: list[int], a: int, b: int, x: int):
    implementation = solution_class()
    return implementation.minimum_jumps(forbidden, a, b, x)


def assert_minimum_jumps(result: int, expected: int) -> bool:
    assert result == expected
    return True
