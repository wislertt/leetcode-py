def run_count_special_subsequences(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.count_special_subsequences(nums)


def assert_count_special_subsequences(result: int, expected: int) -> bool:
    assert result == expected
    return True
