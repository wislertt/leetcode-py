def run_maximum_and_sum(solution_class: type, nums: list[int], num_slots: int):
    implementation = solution_class()
    return implementation.maximum_and_sum(nums, num_slots)


def assert_maximum_and_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
