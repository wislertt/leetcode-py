def run_kth_largest_value(solution_class: type, matrix: list[list[int]], k: int):
    implementation = solution_class()
    return implementation.kth_largest_value(matrix, k)


def assert_kth_largest_value(result: int, expected: int) -> bool:
    assert result == expected
    return True
