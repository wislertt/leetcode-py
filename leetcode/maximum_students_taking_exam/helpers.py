def run_max_students(solution_class: type, seats: list[list[str]]):
    implementation = solution_class()
    return implementation.max_students(seats)


def assert_max_students(result: int, expected: int) -> bool:
    assert result == expected
    return True
