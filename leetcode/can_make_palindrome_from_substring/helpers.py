def run_can_make_pali_queries(solution_class: type, s: str, queries: list[list[int]]):
    implementation = solution_class()
    return implementation.can_make_pali_queries(s, queries)


def assert_can_make_pali_queries(result: list[bool], expected: list[bool]) -> bool:
    assert result == expected
    return True
