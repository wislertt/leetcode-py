def run_matrix_block_sum(solution_class: type, mat: list[list[int]], k: int):
    implementation = solution_class()
    return implementation.matrix_block_sum(mat, k)


def assert_matrix_block_sum(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert result == expected
    return True
