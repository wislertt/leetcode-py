def run_two_egg_drop(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.two_egg_drop(n)


def assert_two_egg_drop(result: int, expected: int) -> bool:
    assert result == expected
    return True
