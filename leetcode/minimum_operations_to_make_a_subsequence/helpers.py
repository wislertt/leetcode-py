def run_min_operations(solution_class: type, target: list[int], arr: list[int]):
    implementation = solution_class()
    return implementation.min_operations(target, arr)


def assert_min_operations(result: int, expected: int) -> bool:
    assert result == expected
    return True
