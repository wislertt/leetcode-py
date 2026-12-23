def run_divisor_game(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.divisor_game(n)


def assert_divisor_game(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
