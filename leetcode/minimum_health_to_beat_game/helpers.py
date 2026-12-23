def run_minimum_health(solution_class: type, damage: list[int], armor: int):
    implementation = solution_class()
    return implementation.minimum_health(damage, armor)


def assert_minimum_health(result: int, expected: int) -> bool:
    assert result == expected
    return True
