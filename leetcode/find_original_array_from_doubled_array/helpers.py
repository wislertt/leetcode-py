def run_find_original_array(solution_class: type, changed: list[int]):
    implementation = solution_class()
    return implementation.find_original_array(changed)


def assert_find_original_array(result: list[int], expected: list[int]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
