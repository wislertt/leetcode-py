def run_minimum_incompatibility(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.minimum_incompatibility(nums, k)


def assert_minimum_incompatibility(result: int, expected: int) -> bool:
    assert result == expected
    return True
