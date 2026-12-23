def run_is_good_array(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.is_good_array(nums)


def assert_is_good_array(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
