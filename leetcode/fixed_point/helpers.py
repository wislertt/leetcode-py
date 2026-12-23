def run_fixed_point(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.fixed_point(arr)


def assert_fixed_point(result: int, expected: int) -> bool:
    assert result == expected
    return True
