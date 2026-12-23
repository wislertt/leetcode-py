def run_find_the_distance_value(solution_class: type, arr1: list[int], arr2: list[int], d: int):
    implementation = solution_class()
    return implementation.find_the_distance_value(arr1, arr2, d)


def assert_find_the_distance_value(result: int, expected: int) -> bool:
    assert result == expected
    return True
