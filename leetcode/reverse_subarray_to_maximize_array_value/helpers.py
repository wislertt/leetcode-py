def run_max_value_after_reverse(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.max_value_after_reverse(nums)


def assert_max_value_after_reverse(result: int, expected: int) -> bool:
    assert result == expected
    return True
