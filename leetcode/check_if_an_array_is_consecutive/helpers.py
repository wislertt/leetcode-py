def run_is_consecutive(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.is_consecutive(nums)


def assert_is_consecutive(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
