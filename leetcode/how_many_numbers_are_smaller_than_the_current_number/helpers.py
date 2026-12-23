def run_smaller_numbers_than_current(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.smaller_numbers_than_current(nums)


def assert_smaller_numbers_than_current(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
