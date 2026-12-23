def run_min_difference(solution_class: type, nums: list[int], queries: list[list[int]]):
    implementation = solution_class()
    return implementation.min_difference(nums, queries)


def assert_min_difference(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
