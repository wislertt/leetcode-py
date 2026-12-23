def run_unique_occurrences(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.unique_occurrences(arr)


def assert_unique_occurrences(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
