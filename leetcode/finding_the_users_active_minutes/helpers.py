def run_finding_users_active_minutes(solution_class: type, logs: list[list[int]], k: int):
    implementation = solution_class()
    return implementation.finding_users_active_minutes(logs, k)


def assert_finding_users_active_minutes(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
