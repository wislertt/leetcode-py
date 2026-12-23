def run_find_best_value(solution_class: type, arr: list[int], target: int):
    implementation = solution_class()
    return implementation.find_best_value(arr, target)


def assert_find_best_value(result: int, expected: int) -> bool:
    assert result == expected
    return True
