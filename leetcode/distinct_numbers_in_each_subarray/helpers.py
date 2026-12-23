def run_distinct_numbers(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.distinct_numbers(nums, k)


def assert_distinct_numbers(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
