def run_maximum_difference(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.maximum_difference(nums)


def assert_maximum_difference(result: int, expected: int) -> bool:
    assert result == expected
    return True
