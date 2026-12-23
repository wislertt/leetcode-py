def run_max_score_indices(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.max_score_indices(nums)


def assert_max_score_indices(result: list[int], expected: list[int]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
