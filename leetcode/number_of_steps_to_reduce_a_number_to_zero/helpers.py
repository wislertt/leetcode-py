def run_number_of_steps(solution_class: type, num: int):
    implementation = solution_class()
    return implementation.number_of_steps(num)


def assert_number_of_steps(result: int, expected: int) -> bool:
    assert result == expected
    return True
