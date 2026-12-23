def run_mct_from_leaf_values(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.mct_from_leaf_values(arr)


def assert_mct_from_leaf_values(result: int, expected: int) -> bool:
    assert result == expected
    return True
