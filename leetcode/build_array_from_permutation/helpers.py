def run_build_array(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.build_array(nums)


def assert_build_array(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
