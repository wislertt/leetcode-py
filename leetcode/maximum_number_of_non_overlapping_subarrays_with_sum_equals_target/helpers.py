def run_max_non_overlapping(solution_class: type, nums: list[int], target: int):
    implementation = solution_class()
    return implementation.max_non_overlapping(nums, target)


def assert_max_non_overlapping(result: int, expected: int) -> bool:
    assert result == expected
    return True
