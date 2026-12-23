def run_minimum_sum(solution_class: type, num: int):
    implementation = solution_class()
    return implementation.minimum_sum(num)


def assert_minimum_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
