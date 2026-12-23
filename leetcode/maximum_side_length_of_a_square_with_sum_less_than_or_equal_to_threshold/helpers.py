def run_max_side_length(solution_class: type, mat: list[list[int]], threshold: int):
    implementation = solution_class()
    return implementation.max_side_length(mat, threshold)


def assert_max_side_length(result: int, expected: int) -> bool:
    assert result == expected
    return True
