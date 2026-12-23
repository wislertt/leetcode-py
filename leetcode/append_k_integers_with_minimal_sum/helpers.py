def run_minimal_k_sum(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.minimal_k_sum(nums, k)


def assert_minimal_k_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
