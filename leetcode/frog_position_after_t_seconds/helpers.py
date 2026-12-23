def run_frog_position(solution_class: type, n: int, edges: list[list[int]], t: int, target: int):
    implementation = solution_class()
    return implementation.frog_position(n, edges, t, target)


def assert_frog_position(result: float, expected: float) -> bool:
    assert abs(result - expected) <= 1e-5
    return True
