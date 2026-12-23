def run_distinct_echo_substrings(solution_class: type, text: str):
    implementation = solution_class()
    return implementation.distinct_echo_substrings(text)


def assert_distinct_echo_substrings(result: int, expected: int) -> bool:
    assert result == expected
    return True
