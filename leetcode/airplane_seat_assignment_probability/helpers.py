import math


def run_nth_person_gets_nth_seat(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.nth_person_gets_nth_seat(n)


def assert_nth_person_gets_nth_seat(result: float, expected: float) -> bool:
    assert math.isclose(result, expected, abs_tol=1e-5)
    return True
