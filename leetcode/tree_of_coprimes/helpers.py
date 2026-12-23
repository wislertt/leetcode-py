def run_get_coprimes(solution_class: type, nums: list[int], edges: list[list[int]]):
    implementation = solution_class()
    return implementation.get_coprimes(nums, edges)


def assert_get_coprimes(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
