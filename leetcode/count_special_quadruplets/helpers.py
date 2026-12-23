def run_count_quadruplets(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.count_quadruplets(nums)


def assert_count_quadruplets(result: int, expected: int) -> bool:
    assert result == expected
    return True
