def run_critical_connections(solution_class: type, n: int, connections: list[list[int]]):
    implementation = solution_class()
    return implementation.critical_connections(n, connections)


def assert_critical_connections(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert sorted(sorted(edge) for edge in result) == sorted(sorted(edge) for edge in expected)
    return True
