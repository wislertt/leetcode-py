def run_min_start_value(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.min_start_value(nums)


def assert_min_start_value(result: int, expected: int) -> bool:
    assert result == expected
    return True
