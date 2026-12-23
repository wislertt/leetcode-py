def run_max_abs_val_expr(solution_class: type, arr1: list[int], arr2: list[int]):
    implementation = solution_class()
    return implementation.max_abs_val_expr(arr1, arr2)


def assert_max_abs_val_expr(result: int, expected: int) -> bool:
    assert result == expected
    return True
