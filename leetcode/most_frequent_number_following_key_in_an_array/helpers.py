def run_most_frequent(solution_class: type, nums: list[int], key: int):
    implementation = solution_class()
    return implementation.most_frequent(nums, key)


def assert_most_frequent(result: int, expected: int) -> bool:
    assert result == expected
    return True
