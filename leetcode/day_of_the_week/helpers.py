def run_day_of_the_week(solution_class: type, day: int, month: int, year: int):
    implementation = solution_class()
    return implementation.day_of_the_week(day, month, year)


def assert_day_of_the_week(result: str, expected: str) -> bool:
    assert result == expected
    return True
