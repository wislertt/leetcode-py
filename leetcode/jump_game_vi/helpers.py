def run_max_result(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.max_result(nums, k)


def assert_max_result(result: int, expected: int) -> bool:
    assert result == expected
    return True
