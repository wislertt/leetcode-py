def run_count_subranges(solution_class: type, nums1: list[int], nums2: list[int]):
    implementation = solution_class()
    return implementation.count_subranges(nums1, nums2)


def assert_count_subranges(result: int, expected: int) -> bool:
    assert result == expected
    return True
