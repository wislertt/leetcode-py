def run_maximum_sum(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.maximum_sum(arr)


def assert_maximum_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
