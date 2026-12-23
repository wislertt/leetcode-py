def run_is_decomposable(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.is_decomposable(s)


def assert_is_decomposable(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
