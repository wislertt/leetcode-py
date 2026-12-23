def run_day_of_year(solution_class: type, date: str):
    implementation = solution_class()
    return implementation.day_of_year(date)


def assert_day_of_year(result: int, expected: int) -> bool:
    assert result == expected
    return True
