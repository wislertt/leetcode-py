def run_two_out_of_three(
    solution_class: type, nums1: list[int], nums2: list[int], nums3: list[int]
):
    implementation = solution_class()
    return implementation.two_out_of_three(nums1, nums2, nums3)


def assert_two_out_of_three(result: list[int], expected: list[int]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
