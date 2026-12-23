def run_k_weakest_rows(solution_class: type, mat: list[list[int]], k: int):
    implementation = solution_class()
    return implementation.k_weakest_rows(mat, k)


def assert_k_weakest_rows(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
