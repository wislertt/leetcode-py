def run_maximum_unique_subarray(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.maximum_unique_subarray(nums)


def assert_maximum_unique_subarray(result: int, expected: int) -> bool:
    assert result == expected
    return True
