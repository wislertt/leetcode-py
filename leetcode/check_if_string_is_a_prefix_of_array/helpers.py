def run_is_prefix_string(solution_class: type, s: str, words: list[str]):
    implementation = solution_class()
    return implementation.is_prefix_string(s, words)


def assert_is_prefix_string(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
