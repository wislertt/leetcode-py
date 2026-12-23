def run_min_changes(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.min_changes(nums, k)


def assert_min_changes(result: int, expected: int) -> bool:
    assert result == expected
    return True
