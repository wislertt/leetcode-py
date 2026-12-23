def run_maximum_subsequence_count(solution_class: type, text: str, pattern: str):
    implementation = solution_class()
    return implementation.maximum_subsequence_count(text, pattern)


def assert_maximum_subsequence_count(result: int, expected: int) -> bool:
    assert result == expected
    return True
