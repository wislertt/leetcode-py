def run_halve_array(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.halve_array(nums)


def assert_halve_array(result: int, expected: int) -> bool:
    assert result == expected
    return True
