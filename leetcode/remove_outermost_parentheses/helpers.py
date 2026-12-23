def run_remove_outer_parentheses(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.remove_outer_parentheses(s)


def assert_remove_outer_parentheses(result: str, expected: str) -> bool:
    assert result == expected
    return True
