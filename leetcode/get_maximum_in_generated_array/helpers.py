def run_get_maximum_generated(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.get_maximum_generated(n)


def assert_get_maximum_generated(result: int, expected: int) -> bool:
    assert result == expected
    return True
