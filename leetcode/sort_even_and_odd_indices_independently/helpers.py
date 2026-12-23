def run_sort_even_odd(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.sort_even_odd(nums)


def assert_sort_even_odd(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
