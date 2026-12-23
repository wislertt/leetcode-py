def run_count_even(solution_class: type, num: int):
    implementation = solution_class()
    return implementation.count_even(num)


def assert_count_even(result: int, expected: int) -> bool:
    assert result == expected
    return True
