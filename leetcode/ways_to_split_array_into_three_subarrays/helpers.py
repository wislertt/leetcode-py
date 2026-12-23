def run_ways_to_split(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.ways_to_split(nums)


def assert_ways_to_split(result: int, expected: int) -> bool:
    assert result == expected
    return True
