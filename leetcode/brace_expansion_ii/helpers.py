def run_brace_expansion_ii(solution_class: type, expression: str):
    implementation = solution_class()
    return implementation.brace_expansion_ii(expression)


def assert_brace_expansion_ii(result: list[str], expected: list[str]) -> bool:
    assert result == expected
    return True
