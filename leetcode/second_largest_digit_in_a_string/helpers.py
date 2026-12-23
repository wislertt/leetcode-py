def run_second_highest(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.second_highest(s)


def assert_second_highest(result: int, expected: int) -> bool:
    assert result == expected
    return True
