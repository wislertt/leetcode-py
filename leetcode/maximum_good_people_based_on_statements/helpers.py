def run_maximum_good(solution_class: type, statements: list[list[int]]):
    implementation = solution_class()
    return implementation.maximum_good(statements)


def assert_maximum_good(result: int, expected: int) -> bool:
    assert result == expected
    return True
