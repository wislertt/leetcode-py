def run_max_number_of_families(solution_class: type, n: int, reserved_seats: list[list[int]]):
    implementation = solution_class()
    return implementation.max_number_of_families(n, reserved_seats)


def assert_max_number_of_families(result: int, expected: int) -> bool:
    assert result == expected
    return True
