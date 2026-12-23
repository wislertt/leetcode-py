def run_smallest_equal(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.smallest_equal(nums)


def assert_smallest_equal(result: int, expected: int) -> bool:
    assert result == expected
    return True
