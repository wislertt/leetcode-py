def run_maximum_number(solution_class: type, num: str, change: list[int]):
    implementation = solution_class()
    return implementation.maximum_number(num, change)


def assert_maximum_number(result: str, expected: str) -> bool:
    assert result == expected
    return True
