def run_max_size_slices(solution_class: type, slices: list[int]):
    implementation = solution_class()
    return implementation.max_size_slices(slices)


def assert_max_size_slices(result: int, expected: int) -> bool:
    assert result == expected
    return True
