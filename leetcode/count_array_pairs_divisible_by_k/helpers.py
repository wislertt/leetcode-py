def run_count_pairs(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.count_pairs(nums, k)


def assert_count_pairs(result: int, expected: int) -> bool:
    assert result == expected
    return True
