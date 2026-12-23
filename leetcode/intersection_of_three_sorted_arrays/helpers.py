def run_arrays_intersection(
    solution_class: type, arr1: list[int], arr2: list[int], arr3: list[int]
):
    implementation = solution_class()
    return implementation.arrays_intersection(arr1, arr2, arr3)


def assert_arrays_intersection(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
