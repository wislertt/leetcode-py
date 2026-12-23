def run_sum_game(solution_class: type, num: str):
    implementation = solution_class()
    return implementation.sum_game(num)


def assert_sum_game(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
