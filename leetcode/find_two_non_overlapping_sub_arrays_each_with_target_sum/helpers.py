def run_min_sum_of_lengths(solution_class: type, arr: list[int], target: int):
    implementation = solution_class()
    return implementation.min_sum_of_lengths(arr, target)


def assert_min_sum_of_lengths(result: int, expected: int) -> bool:
    assert result == expected
    return True
