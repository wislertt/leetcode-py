def run_find_max_value_of_equation(solution_class: type, points: list[list[int]], k: int):
    implementation = solution_class()
    return implementation.find_max_value_of_equation(points, k)


def assert_find_max_value_of_equation(result: int, expected: int) -> bool:
    assert result == expected
    return True
