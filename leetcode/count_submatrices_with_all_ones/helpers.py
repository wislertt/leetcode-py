def run_num_submat(solution_class: type, mat: list[list[int]]):
    implementation = solution_class()
    return implementation.num_submat(mat)


def assert_num_submat(result: int, expected: int) -> bool:
    assert result == expected
    return True
