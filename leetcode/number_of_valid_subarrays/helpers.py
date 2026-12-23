def run_valid_subarrays(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.valid_subarrays(nums)


def assert_valid_subarrays(result: int, expected: int) -> bool:
    assert result == expected
    return True
