def run_are_connected(solution_class: type, n: int, threshold: int, queries: list[list[int]]):
    implementation = solution_class()
    return implementation.are_connected(n, threshold, queries)


def assert_are_connected(result: list[bool], expected: list[bool]) -> bool:
    assert result == expected
    return True
