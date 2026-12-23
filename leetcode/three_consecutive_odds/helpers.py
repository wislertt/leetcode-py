def run_three_consecutive_odds(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.three_consecutive_odds(arr)


def assert_three_consecutive_odds(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
