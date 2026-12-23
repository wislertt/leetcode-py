def run_sum_four_divisors(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.sum_four_divisors(nums)


def assert_sum_four_divisors(result: int, expected: int) -> bool:
    assert result == expected
    return True
