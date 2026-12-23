def run_process_queries(solution_class: type, queries: list[int], m: int):
    implementation = solution_class()
    return implementation.process_queries(queries, m)


def assert_process_queries(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
