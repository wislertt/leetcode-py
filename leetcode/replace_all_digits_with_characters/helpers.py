def run_replace_digits(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.replace_digits(s)


def assert_replace_digits(result: str, expected: str) -> bool:
    assert result == expected
    return True
