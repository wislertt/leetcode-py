def run_min_swaps(solution_class: type, data: list[int]):
    implementation = solution_class()
    return implementation.min_swaps(data)


def assert_min_swaps(result: int, expected: int) -> bool:
    assert result == expected
    return True
