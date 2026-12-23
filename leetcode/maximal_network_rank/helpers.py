def run_maximal_network_rank(solution_class: type, n: int, roads: list[list[int]]):
    implementation = solution_class()
    return implementation.maximal_network_rank(n, roads)


def assert_maximal_network_rank(result: int, expected: int) -> bool:
    assert result == expected
    return True
