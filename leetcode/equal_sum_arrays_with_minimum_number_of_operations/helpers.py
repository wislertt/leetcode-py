def run_min_operations(solution_class: type, nums1: list[int], nums2: list[int]):
    implementation = solution_class()
    return implementation.min_operations(nums1, nums2)


def assert_min_operations(result: int, expected: int) -> bool:
    assert result == expected
    return True
