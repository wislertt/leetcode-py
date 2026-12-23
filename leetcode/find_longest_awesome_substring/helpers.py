def run_longest_awesome(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.longest_awesome(s)


def assert_longest_awesome(result: int, expected: int) -> bool:
    assert result == expected
    return True
