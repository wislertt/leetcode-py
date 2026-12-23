def run_min_jumps(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.min_jumps(arr)


def assert_min_jumps(result: int, expected: int) -> bool:
    assert result == expected
    return True
