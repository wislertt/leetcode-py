def run_max_value(solution_class: type, n: str, x: int):
    implementation = solution_class()
    return implementation.max_value(n, x)


def assert_max_value(result: str, expected: str) -> bool:
    assert result == expected
    return True
