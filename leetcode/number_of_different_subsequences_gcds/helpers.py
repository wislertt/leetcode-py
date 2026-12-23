def run_count_different_subsequence_gcds(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.count_different_subsequence_gcds(nums)


def assert_count_different_subsequence_gcds(result: int, expected: int) -> bool:
    assert result == expected
    return True
