def run_number_of_combinations(solution_class: type, num: str):
    implementation = solution_class()
    return implementation.number_of_combinations(num)


def assert_number_of_combinations(result: int, expected: int) -> bool:
    assert result == expected
    return True
