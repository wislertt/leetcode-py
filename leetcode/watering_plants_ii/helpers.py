def run_minimum_refill(solution_class: type, plants: list[int], capacity_a: int, capacity_b: int):
    implementation = solution_class()
    return implementation.minimum_refill(plants, capacity_a, capacity_b)


def assert_minimum_refill(result: int, expected: int) -> bool:
    assert result == expected
    return True
