def run_element_in_nums(solution_class: type, nums: list[int], queries: list[list[int]]):
    implementation = solution_class()
    return implementation.element_in_nums(nums, queries)


def assert_element_in_nums(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
