def run_subarrays_with_more_zeros_than_ones(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.subarrays_with_more_zeros_than_ones(nums)


def assert_subarrays_with_more_zeros_than_ones(result: int, expected: int) -> bool:
    assert result == expected
    return True
