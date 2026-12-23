def run_make_connected(solution_class: type, n: int, connections: list[list[int]]):
    implementation = solution_class()
    return implementation.make_connected(n, connections)


def assert_make_connected(result: int, expected: int) -> bool:
    assert result == expected
    return True
