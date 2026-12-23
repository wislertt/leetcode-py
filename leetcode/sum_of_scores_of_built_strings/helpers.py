def run_sum_scores(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.sum_scores(s)


def assert_sum_scores(result: int, expected: int) -> bool:
    assert result == expected
    return True
