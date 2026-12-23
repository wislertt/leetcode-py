def run_next_beautiful_number(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.next_beautiful_number(n)


def assert_next_beautiful_number(result: int, expected: int) -> bool:
    assert result == expected
    return True
