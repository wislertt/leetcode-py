def run_solve(solution_class: type, nums: list[int], queries: list[list[int]]):
    implementation = solution_class()
    return implementation.solve(nums, queries)


def assert_solve(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
