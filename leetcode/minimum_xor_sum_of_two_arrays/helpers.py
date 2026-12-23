def run_minimum_xor_sum(solution_class: type, nums1: list[int], nums2: list[int]):
    implementation = solution_class()
    return implementation.minimum_xor_sum(nums1, nums2)


def assert_minimum_xor_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
