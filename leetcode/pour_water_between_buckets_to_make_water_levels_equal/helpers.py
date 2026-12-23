import math


def run_equalize_water(solution_class: type, buckets: list[int], loss: int):
    implementation = solution_class()
    return implementation.equalize_water(buckets, loss)


def assert_equalize_water(result: float, expected: float) -> bool:
    # LeetCode accepts answers within 1e-5 of the reference
    assert math.isclose(result, expected, rel_tol=0.0, abs_tol=1e-5)
    return True
