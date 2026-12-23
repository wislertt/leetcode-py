def run_add_negabinary(solution_class: type, arr1: list[int], arr2: list[int]):
    implementation = solution_class()
    return implementation.add_negabinary(arr1, arr2)


def assert_add_negabinary(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
