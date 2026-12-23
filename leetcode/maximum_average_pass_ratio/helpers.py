def run_max_average_ratio(solution_class: type, classes: list[list[int]], extra_students: int):
    implementation = solution_class()
    return implementation.max_average_ratio(classes, extra_students)


def assert_max_average_ratio(result: float, expected: float) -> bool:
    assert abs(result - expected) <= 1e-5
    return True
