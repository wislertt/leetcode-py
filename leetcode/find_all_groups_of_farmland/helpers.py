def run_find_farmland(solution_class: type, land: list[list[int]]):
    implementation = solution_class()
    return implementation.find_farmland(land)


def assert_find_farmland(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
