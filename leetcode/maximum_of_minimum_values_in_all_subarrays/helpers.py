def run_find_maximums(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.find_maximums(nums)


def assert_find_maximums(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
