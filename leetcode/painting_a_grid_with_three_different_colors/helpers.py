def run_color_the_grid(solution_class: type, m: int, n: int):
    implementation = solution_class()
    return implementation.color_the_grid(m, n)


def assert_color_the_grid(result: int, expected: int) -> bool:
    assert result == expected
    return True
