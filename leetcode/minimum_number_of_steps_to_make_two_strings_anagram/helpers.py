def run_min_steps(solution_class: type, s: str, t: str):
    implementation = solution_class()
    return implementation.min_steps(s, t)


def assert_min_steps(result: int, expected: int) -> bool:
    assert result == expected
    return True
