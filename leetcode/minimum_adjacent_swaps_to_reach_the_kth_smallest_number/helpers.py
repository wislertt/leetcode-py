def run_get_min_swaps(solution_class: type, num: str, k: int):
    implementation = solution_class()
    return implementation.get_min_swaps(num, k)


def assert_get_min_swaps(result: int, expected: int) -> bool:
    assert result == expected
    return True
