def run_min_space_wasted_k_resizing(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.min_space_wasted_k_resizing(nums, k)


def assert_min_space_wasted_k_resizing(result: int, expected: int) -> bool:
    assert result == expected
    return True
