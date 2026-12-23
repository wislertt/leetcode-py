def run_max_two_events(solution_class: type, events: list[list[int]]):
    implementation = solution_class()
    return implementation.max_two_events(events)


def assert_max_two_events(result: int, expected: int) -> bool:
    assert result == expected
    return True
