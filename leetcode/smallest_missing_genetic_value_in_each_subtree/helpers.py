def run_smallest_missing_value_subtree(solution_class: type, parents: list[int], nums: list[int]):
    implementation = solution_class()
    return implementation.smallest_missing_value_subtree(parents, nums)


def assert_smallest_missing_value_subtree(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
