def run_get_averages(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.get_averages(nums, k)


def assert_get_averages(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
