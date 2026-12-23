def run_tiling_rectangle(solution_class: type, n: int, m: int):
    implementation = solution_class()
    return implementation.tiling_rectangle(n, m)


def assert_tiling_rectangle(result: int, expected: int) -> bool:
    assert result == expected
    return True
