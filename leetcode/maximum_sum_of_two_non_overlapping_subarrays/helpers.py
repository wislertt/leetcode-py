def run_max_sum_two_no_overlap(
    solution_class: type, nums: list[int], first_len: int, second_len: int
):
    implementation = solution_class()
    return implementation.max_sum_two_no_overlap(nums, first_len, second_len)


def assert_max_sum_two_no_overlap(result: int, expected: int) -> bool:
    assert result == expected
    return True
