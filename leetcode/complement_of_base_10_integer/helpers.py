def run_bitwise_complement(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.bitwise_complement(n)


def assert_bitwise_complement(result: int, expected: int) -> bool:
    assert result == expected
    return True
