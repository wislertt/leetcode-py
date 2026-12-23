def run_matrix_rank_transform(solution_class: type, matrix: list[list[int]]):
    implementation = solution_class()
    return implementation.matrix_rank_transform(matrix)


def assert_matrix_rank_transform(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert result == expected
    return True
