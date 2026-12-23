def run_get_probability(solution_class: type, balls: list[int]):
    implementation = solution_class()
    return implementation.get_probability(balls)


def assert_get_probability(result: float, expected: float) -> bool:
    assert abs(result - expected) < 1e-5
    return True
