def run_check_arithmetic_subarrays(
    solution_class: type, nums: list[int], left: list[int], right: list[int]
):
    implementation = solution_class()
    return implementation.check_arithmetic_subarrays(nums, left, right)


def assert_check_arithmetic_subarrays(result: list[bool], expected: list[bool]) -> bool:
    assert result == expected
    return True
