def run_find_gcd(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.find_gcd(nums)


def assert_find_gcd(result: int, expected: int) -> bool:
    assert result == expected
    return True
