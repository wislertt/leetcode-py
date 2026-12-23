def run_num_special(solution_class: type, mat: list[list[int]]):
    implementation = solution_class()
    return implementation.num_special(mat)


def assert_num_special(result: int, expected: int) -> bool:
    assert result == expected
    return True
