def run_reformat_number(solution_class: type, number: str):
    implementation = solution_class()
    return implementation.reformat_number(number)


def assert_reformat_number(result: str, expected: str) -> bool:
    assert result == expected
    return True
