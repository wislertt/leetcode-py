def run_get_lucky(solution_class: type, s: str, k: int):
    implementation = solution_class()
    return implementation.get_lucky(s, k)


def assert_get_lucky(result: int, expected: int) -> bool:
    assert result == expected
    return True
