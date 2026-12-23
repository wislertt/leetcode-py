def run_widest_pair_of_indices(solution_class: type, nums1: list[int], nums2: list[int]):
    implementation = solution_class()
    return implementation.widest_pair_of_indices(nums1, nums2)


def assert_widest_pair_of_indices(result: int, expected: int) -> bool:
    assert result == expected
    return True
