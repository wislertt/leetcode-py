def run_maximum_sum_score(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.maximum_sum_score(nums)


def assert_maximum_sum_score(result: int, expected: int) -> bool:
    assert result == expected
    return True
