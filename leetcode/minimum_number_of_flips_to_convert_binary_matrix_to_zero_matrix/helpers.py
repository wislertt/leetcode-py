def run_min_flips(solution_class: type, mat: list[list[int]]):
    implementation = solution_class()
    return implementation.min_flips(mat)


def assert_min_flips(result: int, expected: int) -> bool:
    assert result == expected
    return True
