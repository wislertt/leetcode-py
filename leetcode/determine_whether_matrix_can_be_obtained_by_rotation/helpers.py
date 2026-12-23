def run_find_rotation(solution_class: type, mat: list[list[int]], target: list[list[int]]):
    implementation = solution_class()
    return implementation.find_rotation(mat, target)


def assert_find_rotation(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
