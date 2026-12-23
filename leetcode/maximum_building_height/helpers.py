def run_max_building(solution_class: type, n: int, restrictions: list[list[int]]):
    implementation = solution_class()
    return implementation.max_building(n, restrictions)


def assert_max_building(result: int, expected: int) -> bool:
    assert result == expected
    return True
