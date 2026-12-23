def run_minimum_abs_difference(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.minimum_abs_difference(arr)


def assert_minimum_abs_difference(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert result == expected
    return True
