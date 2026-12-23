def run_num_triplets(solution_class: type, nums1: list[int], nums2: list[int]):
    implementation = solution_class()
    return implementation.num_triplets(nums1, nums2)


def assert_num_triplets(result: int, expected: int) -> bool:
    assert result == expected
    return True
