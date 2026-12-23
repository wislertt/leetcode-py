def run_base_neg2(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.base_neg2(n)


def assert_base_neg2(result: str, expected: str) -> bool:
    assert result == expected
    return True
