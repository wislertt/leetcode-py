def run_target_indices(solution_class: type, nums: list[int], target: int):
    implementation = solution_class()
    return implementation.target_indices(nums, target)


def assert_target_indices(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
