def run_maximize_xor(solution_class: type, nums: list[int], queries: list[list[int]]):
    implementation = solution_class()
    return implementation.maximize_xor(nums, queries)


def assert_maximize_xor(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
