def run_min_elements(solution_class: type, nums: list[int], limit: int, goal: int):
    implementation = solution_class()
    return implementation.min_elements(nums, limit, goal)


def assert_min_elements(result: int, expected: int) -> bool:
    assert result == expected
    return True
