def run_maximum_score(solution_class: type, a: int, b: int, c: int):
    implementation = solution_class()
    return implementation.maximum_score(a, b, c)


def assert_maximum_score(result: int, expected: int) -> bool:
    assert result == expected
    return True
