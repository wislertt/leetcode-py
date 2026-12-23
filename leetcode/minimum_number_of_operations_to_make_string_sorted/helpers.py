def run_make_string_sorted(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.make_string_sorted(s)


def assert_make_string_sorted(result: int, expected: int) -> bool:
    assert result == expected
    return True
