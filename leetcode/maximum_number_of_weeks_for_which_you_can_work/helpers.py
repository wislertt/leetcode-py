def run_number_of_weeks(solution_class: type, milestones: list[int]):
    implementation = solution_class()
    return implementation.number_of_weeks(milestones)


def assert_number_of_weeks(result: int, expected: int) -> bool:
    assert result == expected
    return True
