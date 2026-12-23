def run_smallest_number(solution_class: type, num: int):
    implementation = solution_class()
    return implementation.smallest_number(num)


def assert_smallest_number(result: int, expected: int) -> bool:
    assert result == expected
    return True
