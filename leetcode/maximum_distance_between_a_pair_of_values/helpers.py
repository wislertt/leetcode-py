def run_max_distance(solution_class: type, nums1: list[int], nums2: list[int]):
    implementation = solution_class()
    return implementation.max_distance(nums1, nums2)


def assert_max_distance(result: int, expected: int) -> bool:
    assert result == expected
    return True
