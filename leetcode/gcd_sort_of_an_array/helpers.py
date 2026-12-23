def run_gcd_sort(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.gcd_sort(nums)


def assert_gcd_sort(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
