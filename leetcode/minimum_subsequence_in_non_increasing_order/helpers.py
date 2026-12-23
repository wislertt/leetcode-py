def run_min_subsequence(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.min_subsequence(nums)


def assert_min_subsequence(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
