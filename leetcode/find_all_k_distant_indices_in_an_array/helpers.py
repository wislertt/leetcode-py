def run_find_k_distant_indices(solution_class: type, nums: list[int], key: int, k: int):
    implementation = solution_class()
    return implementation.find_k_distant_indices(nums, key, k)


def assert_find_k_distant_indices(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
