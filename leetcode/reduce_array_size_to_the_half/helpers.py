def run_min_set_size(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.min_set_size(arr)


def assert_min_set_size(result: int, expected: int) -> bool:
    assert result == expected
    return True
