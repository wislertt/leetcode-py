def run_number_of_good_subsets(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.number_of_good_subsets(nums)


def assert_number_of_good_subsets(result: int, expected: int) -> bool:
    assert result == expected
    return True
