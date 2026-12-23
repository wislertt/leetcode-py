def run_prev_perm_opt1(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.prev_perm_opt1(arr)


def assert_prev_perm_opt1(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
