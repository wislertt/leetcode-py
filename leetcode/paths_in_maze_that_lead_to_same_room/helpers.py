def run_number_of_paths(solution_class: type, n: int, corridors: list[list[int]]):
    implementation = solution_class()
    return implementation.number_of_paths(n, corridors)


def assert_number_of_paths(result: int, expected: int) -> bool:
    assert result == expected
    return True
