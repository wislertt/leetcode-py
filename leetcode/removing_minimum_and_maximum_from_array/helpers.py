def run_minimum_deletions(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.minimum_deletions(nums)


def assert_minimum_deletions(result: int, expected: int) -> bool:
    assert result == expected
    return True
