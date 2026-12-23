def run_can_form_array(solution_class: type, arr: list[int], pieces: list[list[int]]):
    implementation = solution_class()
    return implementation.can_form_array(arr, pieces)


def assert_can_form_array(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
