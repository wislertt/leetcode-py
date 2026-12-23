def run_get_max_len(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.get_max_len(nums)


def assert_get_max_len(result: int, expected: int) -> bool:
    assert result == expected
    return True
