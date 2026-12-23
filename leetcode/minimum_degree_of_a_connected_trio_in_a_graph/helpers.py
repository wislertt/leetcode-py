def run_min_trio_degree(solution_class: type, n: int, edges: list[list[int]]):
    implementation = solution_class()
    return implementation.min_trio_degree(n, edges)


def assert_min_trio_degree(result: int, expected: int) -> bool:
    assert result == expected
    return True
