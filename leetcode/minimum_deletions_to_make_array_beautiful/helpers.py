def run_min_deletion(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.min_deletion(nums)


def assert_min_deletion(result: int, expected: int) -> bool:
    assert result == expected
    return True
