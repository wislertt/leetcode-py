def run_count_good_numbers(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.count_good_numbers(n)


def assert_count_good_numbers(result: int, expected: int) -> bool:
    assert result == expected
    return True
