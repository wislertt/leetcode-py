def run_number_of_days(solution_class: type, year: int, month: int):
    implementation = solution_class()
    return implementation.number_of_days(year, month)


def assert_number_of_days(result: int, expected: int) -> bool:
    assert result == expected
    return True
