def run_largest_subarray(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.largest_subarray(nums, k)


def assert_largest_subarray(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
