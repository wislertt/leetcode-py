def run_count_balls(solution_class: type, low_limit: int, high_limit: int):
    implementation = solution_class()
    return implementation.count_balls(low_limit, high_limit)


def assert_count_balls(result: int, expected: int) -> bool:
    assert result == expected
    return True
