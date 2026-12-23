def run_sum_of_unique(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.sum_of_unique(nums)


def assert_sum_of_unique(result: int, expected: int) -> bool:
    assert result == expected
    return True
