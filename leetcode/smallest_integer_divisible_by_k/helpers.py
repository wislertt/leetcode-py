def run_smallest_repunit_div_by_k(solution_class: type, k: int):
    implementation = solution_class()
    return implementation.smallest_repunit_div_by_k(k)


def assert_smallest_repunit_div_by_k(result: int, expected: int) -> bool:
    assert result == expected
    return True
