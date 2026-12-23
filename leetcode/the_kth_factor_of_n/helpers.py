def run_kth_factor(solution_class: type, n: int, k: int):
    implementation = solution_class()
    return implementation.kth_factor(n, k)


def assert_kth_factor(result: int, expected: int) -> bool:
    assert result == expected
    return True
