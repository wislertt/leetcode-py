def run_busy_student(
    solution_class: type, start_time: list[int], end_time: list[int], query_time: int
):
    implementation = solution_class()
    return implementation.busy_student(start_time, end_time, query_time)


def assert_busy_student(result: int, expected: int) -> bool:
    assert result == expected
    return True
