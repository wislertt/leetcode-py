def run_largest_multiple_of_three(solution_class: type, digits: list[int]):
    implementation = solution_class()
    return implementation.largest_multiple_of_three(digits)


def assert_largest_multiple_of_three(result: str, expected: str) -> bool:
    assert result == expected
    return True
