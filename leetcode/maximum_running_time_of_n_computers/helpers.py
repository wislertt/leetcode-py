def run_max_run_time(solution_class: type, n: int, batteries: list[int]):
    implementation = solution_class()
    return implementation.max_run_time(n, batteries)


def assert_max_run_time(result: int, expected: int) -> bool:
    assert result == expected
    return True
