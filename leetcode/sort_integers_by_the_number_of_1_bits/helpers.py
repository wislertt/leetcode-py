def run_sort_by_bits(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.sort_by_bits(arr)


def assert_sort_by_bits(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
