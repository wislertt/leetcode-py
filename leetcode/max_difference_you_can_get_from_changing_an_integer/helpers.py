def run_max_diff(solution_class: type, num: int):
    implementation = solution_class()
    return implementation.max_diff(num)


def assert_max_diff(result: int, expected: int) -> bool:
    assert result == expected
    return True
