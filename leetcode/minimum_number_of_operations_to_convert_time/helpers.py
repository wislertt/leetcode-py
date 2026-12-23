def run_convert_time(solution_class: type, current: str, correct: str):
    implementation = solution_class()
    return implementation.convert_time(current, correct)


def assert_convert_time(result: int, expected: int) -> bool:
    assert result == expected
    return True
