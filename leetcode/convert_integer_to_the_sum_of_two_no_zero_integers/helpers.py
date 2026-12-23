def run_get_no_zero_integers(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.get_no_zero_integers(n)


def assert_get_no_zero_integers(result: list[int], expected: list[int]) -> bool:
    # Any valid pair is accepted; expected only fixes the target sum
    assert len(result) == 2
    assert sum(result) == sum(expected)
    assert all(value > 0 and "0" not in str(value) for value in result)
    return True
