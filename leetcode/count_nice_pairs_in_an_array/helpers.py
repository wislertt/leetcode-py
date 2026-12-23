def run_count_nice_pairs(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.count_nice_pairs(nums)


def assert_count_nice_pairs(result: int, expected: int) -> bool:
    assert result == expected
    return True
