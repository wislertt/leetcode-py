def run_diagonal_sort(solution_class: type, mat: list[list[int]]):
    implementation = solution_class()
    return implementation.diagonal_sort(mat)


def assert_diagonal_sort(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert result == expected
    return True
