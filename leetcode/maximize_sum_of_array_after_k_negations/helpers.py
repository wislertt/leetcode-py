def run_largest_sum_after_k_negations(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.largest_sum_after_k_negations(nums, k)


def assert_largest_sum_after_k_negations(result: int, expected: int) -> bool:
    assert result == expected
    return True
