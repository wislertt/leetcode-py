def run_max_sum_div_three(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.max_sum_div_three(nums)


def assert_max_sum_div_three(result: int, expected: int) -> bool:
    assert result == expected
    return True
