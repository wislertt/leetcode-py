def run_find_center(solution_class: type, edges: list[list[int]]):
    implementation = solution_class()
    return implementation.find_center(edges)


def assert_find_center(result: int, expected: int) -> bool:
    assert result == expected
    return True
