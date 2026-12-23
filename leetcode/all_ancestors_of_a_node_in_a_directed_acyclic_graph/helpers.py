def run_get_ancestors(solution_class: type, n: int, edges: list[list[int]]):
    implementation = solution_class()
    return implementation.get_ancestors(n, edges)


def assert_get_ancestors(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert result == expected
    return True
