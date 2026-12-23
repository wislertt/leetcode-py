def run_min_sessions(solution_class: type, tasks: list[int], session_time: int):
    implementation = solution_class()
    return implementation.min_sessions(tasks, session_time)


def assert_min_sessions(result: int, expected: int) -> bool:
    assert result == expected
    return True
