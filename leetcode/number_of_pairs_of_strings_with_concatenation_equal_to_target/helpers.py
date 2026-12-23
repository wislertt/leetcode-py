def run_num_of_pairs(solution_class: type, nums: list[str], target: str):
    implementation = solution_class()
    return implementation.num_of_pairs(nums, target)


def assert_num_of_pairs(result: int, expected: int) -> bool:
    assert result == expected
    return True
