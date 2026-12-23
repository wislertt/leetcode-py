def run_max_sum_after_operation(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.max_sum_after_operation(nums)


def assert_max_sum_after_operation(result: int, expected: int) -> bool:
    assert result == expected
    return True
