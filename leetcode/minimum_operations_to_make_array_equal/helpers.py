def run_min_operations(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.min_operations(n)


def assert_min_operations(result: int, expected: int) -> bool:
    assert result == expected
    return True
