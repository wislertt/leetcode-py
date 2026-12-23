def run_min_number_of_frogs(solution_class: type, croak_of_frogs: str):
    implementation = solution_class()
    return implementation.min_number_of_frogs(croak_of_frogs)


def assert_min_number_of_frogs(result: int, expected: int) -> bool:
    assert result == expected
    return True
