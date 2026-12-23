def run_check_valid(solution_class: type, matrix: list[list[int]]):
    implementation = solution_class()
    return implementation.check_valid(matrix)


def assert_check_valid(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
