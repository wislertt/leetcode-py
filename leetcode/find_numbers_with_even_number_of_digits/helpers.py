def run_find_numbers(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.find_numbers(nums)


def assert_find_numbers(result: int, expected: int) -> bool:
    assert result == expected
    return True
