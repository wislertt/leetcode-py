def run_min_non_zero_product(solution_class: type, p: int):
    implementation = solution_class()
    return implementation.min_non_zero_product(p)


def assert_min_non_zero_product(result: int, expected: int) -> bool:
    assert result == expected
    return True
