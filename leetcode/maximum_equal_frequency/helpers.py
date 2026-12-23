def run_max_equal_freq(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.max_equal_freq(nums)


def assert_max_equal_freq(result: int, expected: int) -> bool:
    assert result == expected
    return True
