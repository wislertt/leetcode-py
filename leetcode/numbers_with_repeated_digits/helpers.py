def run_num_dup_digits_at_most_n(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.num_dup_digits_at_most_n(n)


def assert_num_dup_digits_at_most_n(result: int, expected: int) -> bool:
    assert result == expected
    return True
