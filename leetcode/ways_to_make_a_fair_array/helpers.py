def run_ways_to_make_fair(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.ways_to_make_fair(nums)


def assert_ways_to_make_fair(result: int, expected: int) -> bool:
    assert result == expected
    return True
