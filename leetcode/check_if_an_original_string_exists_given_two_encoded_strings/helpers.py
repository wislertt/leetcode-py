def run_possibly_equals(solution_class: type, s1: str, s2: str):
    implementation = solution_class()
    return implementation.possibly_equals(s1, s2)


def assert_possibly_equals(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
