def run_is_possible_divide(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.is_possible_divide(nums, k)


def assert_is_possible_divide(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
