def run_number_of_arrays(solution_class: type, s: str, k: int):
    implementation = solution_class()
    return implementation.number_of_arrays(s, k)


def assert_number_of_arrays(result: int, expected: int) -> bool:
    assert result == expected
    return True
