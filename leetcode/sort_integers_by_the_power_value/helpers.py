def run_get_kth(solution_class: type, lo: int, hi: int, k: int):
    implementation = solution_class()
    return implementation.get_kth(lo, hi, k)


def assert_get_kth(result: int, expected: int) -> bool:
    assert result == expected
    return True
