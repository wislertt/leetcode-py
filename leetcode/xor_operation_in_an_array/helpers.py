def run_xor_operation(solution_class: type, n: int, start: int):
    implementation = solution_class()
    return implementation.xor_operation(n, start)


def assert_xor_operation(result: int, expected: int) -> bool:
    assert result == expected
    return True
