def run_find_lonely(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.find_lonely(nums)


def assert_find_lonely(result: list[int], expected: list[int]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
