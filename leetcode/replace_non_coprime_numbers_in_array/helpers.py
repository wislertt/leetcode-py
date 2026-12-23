def run_replace_non_coprimes(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.replace_non_coprimes(nums)


def assert_replace_non_coprimes(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
