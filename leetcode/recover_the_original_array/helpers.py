def run_recover_array(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.recover_array(nums)


def assert_recover_array(result: list[int], expected: list[int], nums: list[int]) -> bool:
    # Any valid array is accepted: the smallest value of nums fixes k
    assert len(result) == len(expected)
    k = min(result) - min(nums)
    assert k > 0
    assert min(result) > 0
    rebuilt = [*(value - k for value in result), *(value + k for value in result)]
    assert sorted(rebuilt) == sorted(nums)
    return True
