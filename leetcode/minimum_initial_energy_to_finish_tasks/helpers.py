def run_minimum_effort(solution_class: type, tasks: list[list[int]]):
    implementation = solution_class()
    return implementation.minimum_effort(tasks)


def assert_minimum_effort(result: int, expected: int) -> bool:
    assert result == expected
    return True
