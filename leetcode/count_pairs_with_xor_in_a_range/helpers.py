def run_count_pairs(solution_class: type, nums: list[int], low: int, high: int):
    implementation = solution_class()
    return implementation.count_pairs(nums, low, high)


def assert_count_pairs(result: int, expected: int) -> bool:
    assert result == expected
    return True
