def run_count_sub_trees(solution_class: type, n: int, edges: list[list[int]], labels: str):
    implementation = solution_class()
    return implementation.count_sub_trees(n, edges, labels)


def assert_count_sub_trees(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
