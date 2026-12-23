def run_count_hill_valley(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.count_hill_valley(nums)


def assert_count_hill_valley(result: int, expected: int) -> bool:
    assert result == expected
    return True
