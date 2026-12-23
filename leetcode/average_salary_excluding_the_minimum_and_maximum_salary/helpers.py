def run_average(solution_class: type, salary: list[int]):
    implementation = solution_class()
    return implementation.average(salary)


def assert_average(result: float, expected: float) -> bool:
    assert abs(result - expected) < 1e-5
    return True
