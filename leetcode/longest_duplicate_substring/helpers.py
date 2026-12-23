def run_longest_dup_substring(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.longest_dup_substring(s)


def assert_longest_dup_substring(result: str, s: str, expected: str) -> bool:
    # Any duplicated substring of the longest length is valid
    assert len(result) == len(expected)
    first = s.find(result)
    assert first != -1
    assert s.find(result, first + 1) != -1
    return True
