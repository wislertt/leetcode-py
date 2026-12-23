def run_count_k_difference(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.count_k_difference(nums, k)


def assert_count_k_difference(result: int, expected: int) -> bool:
    assert result == expected
    return True
