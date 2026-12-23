def run_sub_array_ranges(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.sub_array_ranges(nums)


def assert_sub_array_ranges(result: int, expected: int) -> bool:
    assert result == expected
    return True
