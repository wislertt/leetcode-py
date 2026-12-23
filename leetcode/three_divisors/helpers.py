def run_is_three(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.is_three(n)


def assert_is_three(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
