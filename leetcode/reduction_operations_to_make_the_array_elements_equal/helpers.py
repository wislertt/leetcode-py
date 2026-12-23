def run_reduction_operations(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.reduction_operations(nums)


def assert_reduction_operations(result: int, expected: int) -> bool:
    assert result == expected
    return True
