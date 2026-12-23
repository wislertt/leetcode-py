def run_max_jumps(solution_class: type, arr: list[int], d: int):
    implementation = solution_class()
    return implementation.max_jumps(arr, d)


def assert_max_jumps(result: int, expected: int) -> bool:
    assert result == expected
    return True
