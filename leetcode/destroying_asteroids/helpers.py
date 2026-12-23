def run_asteroids_destroyed(solution_class: type, mass: int, asteroids: list[int]):
    implementation = solution_class()
    return implementation.asteroids_destroyed(mass, asteroids)


def assert_asteroids_destroyed(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
