def run_die_simulator(solution_class: type, n: int, roll_max: list[int]):
    implementation = solution_class()
    return implementation.die_simulator(n, roll_max)


def assert_die_simulator(result: int, expected: int) -> bool:
    assert result == expected
    return True
