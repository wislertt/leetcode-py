def run_camel_match(solution_class: type, queries: list[str], pattern: str):
    implementation = solution_class()
    return implementation.camel_match(queries, pattern)


def assert_camel_match(result: list[bool], expected: list[bool]) -> bool:
    assert result == expected
    return True
