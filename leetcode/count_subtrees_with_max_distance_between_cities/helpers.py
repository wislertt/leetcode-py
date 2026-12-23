def run_count_subgraphs_for_each_diameter(solution_class: type, n: int, edges: list[list[int]]):
    implementation = solution_class()
    return implementation.count_subgraphs_for_each_diameter(n, edges)


def assert_count_subgraphs_for_each_diameter(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
