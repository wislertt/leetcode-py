def run_min_pair_sum(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.min_pair_sum(nums)


def assert_min_pair_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
