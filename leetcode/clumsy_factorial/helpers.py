def run_clumsy(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.clumsy(n)


def assert_clumsy(result: int, expected: int) -> bool:
    assert result == expected
    return True
