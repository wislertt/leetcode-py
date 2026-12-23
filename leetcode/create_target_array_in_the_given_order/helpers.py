def run_create_target_array(solution_class: type, nums: list[int], index: list[int]):
    implementation = solution_class()
    return implementation.create_target_array(nums, index)


def assert_create_target_array(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
