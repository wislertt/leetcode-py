def run_maximum_alternating_subarray_sum(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.maximum_alternating_subarray_sum(nums)


def assert_maximum_alternating_subarray_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
