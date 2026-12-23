def run_find_lex_smallest_string(solution_class: type, s: str, a: int, b: int):
    implementation = solution_class()
    return implementation.find_lex_smallest_string(s, a, b)


def assert_find_lex_smallest_string(result: str, expected: str) -> bool:
    assert result == expected
    return True
