def run_ways_to_partition(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.ways_to_partition(nums, k)


def assert_ways_to_partition(result: int, expected: int) -> bool:
    assert result == expected
    return True
