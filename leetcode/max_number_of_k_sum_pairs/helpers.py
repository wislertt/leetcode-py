def run_max_operations(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.max_operations(nums, k)


def assert_max_operations(result: int, expected: int) -> bool:
    assert result == expected
    return True
