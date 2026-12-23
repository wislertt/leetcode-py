def run_max_value(solution_class: type, n: int, index: int, max_sum: int):
    implementation = solution_class()
    return implementation.max_value(n, index, max_sum)


def assert_max_value(result: int, expected: int) -> bool:
    assert result == expected
    return True
