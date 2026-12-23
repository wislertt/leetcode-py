def run_contains_pattern(solution_class: type, arr: list[int], m: int, k: int):
    implementation = solution_class()
    return implementation.contains_pattern(arr, m, k)


def assert_contains_pattern(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
