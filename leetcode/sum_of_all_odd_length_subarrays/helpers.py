def run_sum_odd_length_subarrays(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.sum_odd_length_subarrays(arr)


def assert_sum_odd_length_subarrays(result: int, expected: int) -> bool:
    assert result == expected
    return True
