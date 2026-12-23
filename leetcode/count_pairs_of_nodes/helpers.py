def run_count_pairs(solution_class: type, n: int, edges: list[list[int]], queries: list[int]):
    implementation = solution_class()
    return implementation.count_pairs(n, edges, queries)


def assert_count_pairs(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
