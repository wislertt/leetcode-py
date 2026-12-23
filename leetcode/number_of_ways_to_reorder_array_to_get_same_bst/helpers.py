def run_num_of_ways(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.num_of_ways(nums)


def assert_num_of_ways(result: int, expected: int) -> bool:
    assert result == expected
    return True
