def run_most_competitive(solution_class: type, nums: list[int], k: int):
    implementation = solution_class()
    return implementation.most_competitive(nums, k)


def assert_most_competitive(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
