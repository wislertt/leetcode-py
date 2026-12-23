def run_count_restricted_paths(solution_class: type, n: int, edges: list[list[int]]):
    implementation = solution_class()
    return implementation.count_restricted_paths(n, edges)


def assert_count_restricted_paths(result: int, expected: int) -> bool:
    assert result == expected
    return True
