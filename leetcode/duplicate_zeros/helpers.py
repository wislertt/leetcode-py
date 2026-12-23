def run_duplicate_zeros(solution_class: type, arr: list[int]):
    arr_copy = arr.copy()
    implementation = solution_class()
    implementation.duplicate_zeros(arr_copy)
    return arr_copy


def assert_duplicate_zeros(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
