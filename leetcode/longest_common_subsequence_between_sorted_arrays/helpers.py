def run_longest_common_subsequence(solution_class: type, arrays: list[list[int]]):
    implementation = solution_class()
    return implementation.longest_common_subsequence(arrays)


def assert_longest_common_subsequence(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
