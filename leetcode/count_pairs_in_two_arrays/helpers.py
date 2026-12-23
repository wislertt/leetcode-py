def run_count_pairs(solution_class: type, nums1: list[int], nums2: list[int]):
    implementation = solution_class()
    return implementation.count_pairs(nums1, nums2)


def assert_count_pairs(result: int, expected: int) -> bool:
    assert result == expected
    return True
