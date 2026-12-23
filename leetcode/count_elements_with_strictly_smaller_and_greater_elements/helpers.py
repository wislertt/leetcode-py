def run_count_elements(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.count_elements(nums)


def assert_count_elements(result: int, expected: int) -> bool:
    assert result == expected
    return True
