def run_sum_of_digits(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.sum_of_digits(nums)


def assert_sum_of_digits(result: int, expected: int) -> bool:
    assert result == expected
    return True
