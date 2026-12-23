def run_halves_are_alike(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.halves_are_alike(s)


def assert_halves_are_alike(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
