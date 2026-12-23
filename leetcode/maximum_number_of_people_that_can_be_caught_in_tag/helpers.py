def run_catch_maximum_amountof_people(solution_class: type, team: list[int], dist: int):
    implementation = solution_class()
    return implementation.catch_maximum_amountof_people(team, dist)


def assert_catch_maximum_amountof_people(result: int, expected: int) -> bool:
    assert result == expected
    return True
