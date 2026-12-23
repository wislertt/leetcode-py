def run_make_array_increasing(solution_class: type, arr1: list[int], arr2: list[int]):
    implementation = solution_class()
    return implementation.make_array_increasing(arr1, arr2)


def assert_make_array_increasing(result: int, expected: int) -> bool:
    assert result == expected
    return True
