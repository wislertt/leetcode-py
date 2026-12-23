def run_sum_zero(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.sum_zero(n)


def assert_sum_zero(result: list[int], n: int) -> bool:
    # Any valid array is accepted, so check its properties
    assert len(result) == n
    assert len(set(result)) == n
    assert sum(result) == 0
    return True
