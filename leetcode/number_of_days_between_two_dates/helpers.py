def run_days_between_dates(solution_class: type, date1: str, date2: str):
    implementation = solution_class()
    return implementation.days_between_dates(date1, date2)


def assert_days_between_dates(result: int, expected: int) -> bool:
    assert result == expected
    return True
