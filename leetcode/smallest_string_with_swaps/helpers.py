def run_smallest_string_with_swaps(solution_class: type, s: str, pairs: list[list[int]]):
    implementation = solution_class()
    return implementation.smallest_string_with_swaps(s, pairs)


def assert_smallest_string_with_swaps(result: str, expected: str) -> bool:
    assert result == expected
    return True
