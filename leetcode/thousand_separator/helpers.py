def run_thousand_separator(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.thousand_separator(n)


def assert_thousand_separator(result: str, expected: str) -> bool:
    assert result == expected
    return True
