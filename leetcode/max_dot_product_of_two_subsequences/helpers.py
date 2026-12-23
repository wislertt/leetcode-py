def run_max_dot_product(solution_class: type, nums1: list[int], nums2: list[int]):
    implementation = solution_class()
    return implementation.max_dot_product(nums1, nums2)


def assert_max_dot_product(result: int, expected: int) -> bool:
    assert result == expected
    return True
