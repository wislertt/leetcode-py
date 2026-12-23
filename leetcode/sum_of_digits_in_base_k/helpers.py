def run_sum_base(solution_class: type, n: int, k: int):
    implementation = solution_class()
    return implementation.sum_base(n, k)


def assert_sum_base(result: int, expected: int) -> bool:
    assert result == expected
    return True
