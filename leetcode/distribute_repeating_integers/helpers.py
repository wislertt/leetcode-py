def run_can_distribute(solution_class: type, nums: list[int], quantity: list[int]):
    implementation = solution_class()
    return implementation.can_distribute(nums, quantity)


def assert_can_distribute(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
