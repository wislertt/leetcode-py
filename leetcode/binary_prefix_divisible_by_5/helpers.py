def run_prefixes_div_by5(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.prefixes_div_by5(nums)


def assert_prefixes_div_by5(result: list[bool], expected: list[bool]) -> bool:
    assert result == expected
    return True
