def run_minimize_the_difference(solution_class: type, mat: list[list[int]], target: int):
    implementation = solution_class()
    return implementation.minimize_the_difference(mat, target)


def assert_minimize_the_difference(result: int, expected: int) -> bool:
    assert result == expected
    return True
