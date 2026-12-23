def run_min_abs_difference(solution_class: type, nums: list[int], goal: int):
    implementation = solution_class()
    return implementation.min_abs_difference(nums, goal)


def assert_min_abs_difference(result: int, expected: int) -> bool:
    assert result == expected
    return True
