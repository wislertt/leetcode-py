def run_max_subsequence(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.max_subsequence(nums, k)


def assert_max_subsequence(result: list[int], expected: list[int], nums: list[int], k: int) -> bool:
    # Any subsequence with the largest sum is valid
    assert len(result) == k
    remaining = iter(nums)
    assert all(value in remaining for value in result)
    assert sum(result) == sum(expected)
    return True
