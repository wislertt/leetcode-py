def run_min_insertions(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.min_insertions(s)


def assert_min_insertions(result: int, expected: int) -> bool:
    assert result == expected
    return True
