def run_min_product_sum(solution_class: type, nums1: list[int], nums2: list[int]):
    implementation = solution_class()
    return implementation.min_product_sum(nums1, nums2)


def assert_min_product_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
