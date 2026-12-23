def run_last_substring(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.last_substring(s)


def assert_last_substring(result: str, expected: str) -> bool:
    assert result == expected
    return True
