def run_maximum_time(solution_class: type, time: str):
    implementation = solution_class()
    return implementation.maximum_time(time)


def assert_maximum_time(result: str, expected: str) -> bool:
    assert result == expected
    return True
