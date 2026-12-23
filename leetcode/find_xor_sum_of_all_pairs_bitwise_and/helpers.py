def run_get_xor_sum(solution_class: type, arr1: list[int], arr2: list[int]):
    implementation = solution_class()
    return implementation.get_xor_sum(arr1, arr2)


def assert_get_xor_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
