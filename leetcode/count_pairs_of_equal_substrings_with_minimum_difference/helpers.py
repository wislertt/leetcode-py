def run_count_quadruples(solution_class: type, first_string: str, second_string: str):
    implementation = solution_class()
    return implementation.count_quadruples(first_string, second_string)


def assert_count_quadruples(result: int, expected: int) -> bool:
    assert result == expected
    return True
