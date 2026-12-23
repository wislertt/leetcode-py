def run_find_middle_index(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.find_middle_index(nums)


def assert_find_middle_index(result: int, expected: int) -> bool:
    assert result == expected
    return True
