def run_find_integer(solution_class: type, k: int, digit1: int, digit2: int):
    implementation = solution_class()
    return implementation.find_integer(k, digit1, digit2)


def assert_find_integer(result: int, expected: int) -> bool:
    assert result == expected
    return True
