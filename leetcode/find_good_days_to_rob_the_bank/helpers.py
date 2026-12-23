def run_good_days_to_rob_bank(solution_class: type, security: list[int], time: int):
    implementation = solution_class()
    return implementation.good_days_to_rob_bank(security, time)


def assert_good_days_to_rob_bank(result: list[int], expected: list[int]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
