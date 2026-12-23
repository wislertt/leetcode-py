def run_maximum_69_number(solution_class: type, num: int):
    implementation = solution_class()
    return implementation.maximum_69_number(num)


def assert_maximum_69_number(result: int, expected: int) -> bool:
    assert result == expected
    return True
