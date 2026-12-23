def run_find_closest_number(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.find_closest_number(nums)


def assert_find_closest_number(result: int, expected: int) -> bool:
    assert result == expected
    return True
