def run_make_fancy_string(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.make_fancy_string(s)


def assert_make_fancy_string(result: str, expected: str) -> bool:
    assert result == expected
    return True
