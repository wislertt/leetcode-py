def run_can_choose(solution_class: type, groups: list[list[int]], nums: list[int]):
    implementation = solution_class()
    return implementation.can_choose(groups, nums)


def assert_can_choose(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
