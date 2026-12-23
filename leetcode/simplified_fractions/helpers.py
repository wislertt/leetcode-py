def run_simplified_fractions(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.simplified_fractions(n)


def assert_simplified_fractions(result: list[str], expected: list[str]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
