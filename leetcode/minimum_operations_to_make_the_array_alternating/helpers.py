def run_minimum_operations(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.minimum_operations(nums)


def assert_minimum_operations(result: int, expected: int) -> bool:
    assert result == expected
    return True
