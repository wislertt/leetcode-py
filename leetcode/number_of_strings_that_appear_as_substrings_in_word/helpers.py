def run_num_of_strings(solution_class: type, patterns: list[str], word: str):
    implementation = solution_class()
    return implementation.num_of_strings(patterns, word)


def assert_num_of_strings(result: int, expected: int) -> bool:
    assert result == expected
    return True
