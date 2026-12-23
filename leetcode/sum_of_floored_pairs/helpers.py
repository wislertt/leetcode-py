def run_sum_of_floored_pairs(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.sum_of_floored_pairs(nums)


def assert_sum_of_floored_pairs(result: int, expected: int) -> bool:
    assert result == expected
    return True
