def run_largest_even_sum(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.largest_even_sum(nums, k)


def assert_largest_even_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
