def run_subtract_product_and_sum(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.subtract_product_and_sum(n)


def assert_subtract_product_and_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
