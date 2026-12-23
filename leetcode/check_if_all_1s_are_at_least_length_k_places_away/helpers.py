def run_k_length_apart(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.k_length_apart(nums, k)


def assert_k_length_apart(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
