def run_max_product_path(solution_class: type, grid: list[list[int]]):
    implementation = solution_class()
    return implementation.max_product_path(grid)


def assert_max_product_path(result: int, expected: int) -> bool:
    assert result == expected
    return True
