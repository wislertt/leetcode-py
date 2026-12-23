def run_max_sum_range_query(solution_class: type, nums: list[int], requests: list[list[int]]):
    implementation = solution_class()
    return implementation.max_sum_range_query(nums, requests)


def assert_max_sum_range_query(result: int, expected: int) -> bool:
    assert result == expected
    return True
