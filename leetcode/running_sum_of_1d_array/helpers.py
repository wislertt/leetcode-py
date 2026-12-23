def run_running_sum(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.running_sum(nums)


def assert_running_sum(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
