def run_longest_subsequence(solution_class: type, arr: list[int], difference: int):
    implementation = solution_class()
    return implementation.longest_subsequence(arr, difference)


def assert_longest_subsequence(result: int, expected: int) -> bool:
    assert result == expected
    return True
