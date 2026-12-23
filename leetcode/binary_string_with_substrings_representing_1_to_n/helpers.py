def run_query_string(solution_class: type, s: str, n: int):
    implementation = solution_class()
    return implementation.query_string(s, n)


def assert_query_string(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
