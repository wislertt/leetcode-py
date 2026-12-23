def run_k_mirror(solution_class: type, k: int, n: int):
    implementation = solution_class()
    return implementation.k_mirror(k, n)


def assert_k_mirror(result: int, expected: int) -> bool:
    assert result == expected
    return True
