def run_reformat_date(solution_class: type, date: str):
    implementation = solution_class()
    return implementation.reformat_date(date)


def assert_reformat_date(result: str, expected: str) -> bool:
    assert result == expected
    return True
