def run_distance_to_cycle(solution_class: type, n: int, edges: list[list[int]]):
    implementation = solution_class()
    return implementation.distance_to_cycle(n, edges)


def assert_distance_to_cycle(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
