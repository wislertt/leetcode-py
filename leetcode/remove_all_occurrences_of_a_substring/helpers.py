def run_remove_occurrences(solution_class: type, s: str, part: str):
    implementation = solution_class()
    return implementation.remove_occurrences(s, part)


def assert_remove_occurrences(result: str, expected: str) -> bool:
    assert result == expected
    return True
