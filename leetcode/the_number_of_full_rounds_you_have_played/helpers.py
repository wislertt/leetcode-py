def run_number_of_rounds(solution_class: type, login_time: str, logout_time: str):
    implementation = solution_class()
    return implementation.number_of_rounds(login_time, logout_time)


def assert_number_of_rounds(result: int, expected: int) -> bool:
    assert result == expected
    return True
