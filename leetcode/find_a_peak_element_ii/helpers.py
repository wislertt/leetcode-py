def run_find_peak_grid(solution_class: type, mat: list[list[int]]):
    implementation = solution_class()
    return implementation.find_peak_grid(mat)


def assert_find_peak_grid(result: list[int], mat: list[list[int]], expected: list[int]) -> bool:
    # Any peak is accepted, so check the neighbors rather than exact equality
    assert len(result) == len(expected)
    i, j = result
    assert 0 <= i < len(mat) and 0 <= j < len(mat[0])
    for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
        if 0 <= x < len(mat) and 0 <= y < len(mat[0]):
            assert mat[i][j] > mat[x][y]
    return True
