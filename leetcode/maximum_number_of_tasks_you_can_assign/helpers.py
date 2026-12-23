def run_max_task_assign(
    solution_class: type, tasks: list[int], workers: list[int], pills: int, strength: int
):
    implementation = solution_class()
    return implementation.max_task_assign(tasks, workers, pills, strength)


def assert_max_task_assign(result: int, expected: int) -> bool:
    assert result == expected
    return True
