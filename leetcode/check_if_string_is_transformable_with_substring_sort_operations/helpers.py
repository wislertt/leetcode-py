def run_is_transformable(solution_class: type, s: str, t: str):
    implementation = solution_class()
    return implementation.is_transformable(s, t)


def assert_is_transformable(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
