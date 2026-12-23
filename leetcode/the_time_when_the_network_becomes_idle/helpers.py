def run_network_becomes_idle(solution_class: type, edges: list[list[int]], patience: list[int]):
    implementation = solution_class()
    return implementation.network_becomes_idle(edges, patience)


def assert_network_becomes_idle(result: int, expected: int) -> bool:
    assert result == expected
    return True
