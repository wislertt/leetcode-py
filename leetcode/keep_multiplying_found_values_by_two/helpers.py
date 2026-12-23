def run_find_final_value(solution_class: type, nums: list[int], original: int):
    implementation = solution_class()
    return implementation.find_final_value(nums, original)


def assert_find_final_value(result: int, expected: int) -> bool:
    assert result == expected
    return True
