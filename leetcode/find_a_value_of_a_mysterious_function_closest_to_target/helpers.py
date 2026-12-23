def run_closest_to_target(solution_class: type, arr: list[int], target: int):
    implementation = solution_class()
    return implementation.closest_to_target(arr, target)


def assert_closest_to_target(result: int, expected: int) -> bool:
    assert result == expected
    return True
