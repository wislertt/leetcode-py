def run_get_distances(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.get_distances(arr)


def assert_get_distances(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
