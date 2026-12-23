def run_smallest_divisor(solution_class: type, nums: list[int], threshold: int):
    implementation = solution_class()
    return implementation.smallest_divisor(nums, threshold)


def assert_smallest_divisor(result: int, expected: int) -> bool:
    assert result == expected
    return True
