def run_min_absolute_sum_diff(solution_class: type, nums1: list[int], nums2: list[int]):
    implementation = solution_class()
    return implementation.min_absolute_sum_diff(nums1, nums2)


def assert_min_absolute_sum_diff(result: int, expected: int) -> bool:
    assert result == expected
    return True
