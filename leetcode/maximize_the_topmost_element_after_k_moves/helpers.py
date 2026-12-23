def run_maximum_top(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.maximum_top(nums, k)


def assert_maximum_top(result: int, expected: int) -> bool:
    assert result == expected
    return True
