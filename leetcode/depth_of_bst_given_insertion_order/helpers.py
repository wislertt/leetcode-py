def run_max_depth_bst(solution_class: type, order: list[int]):
    implementation = solution_class()
    return implementation.max_depth_bst(order)


def assert_max_depth_bst(result: int, expected: int) -> bool:
    assert result == expected
    return True
