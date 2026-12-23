def run_sum_of_beauties(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.sum_of_beauties(nums)


def assert_sum_of_beauties(result: int, expected: int) -> bool:
    assert result == expected
    return True
