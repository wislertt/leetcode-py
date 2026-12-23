def run_get_min_distance(solution_class: type, nums: list[int], target: int, start: int):
    implementation = solution_class()
    return implementation.get_min_distance(nums, target, start)


def assert_get_min_distance(result: int, expected: int) -> bool:
    assert result == expected
    return True
