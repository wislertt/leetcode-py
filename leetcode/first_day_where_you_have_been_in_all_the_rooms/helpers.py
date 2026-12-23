def run_first_day_been_in_all_rooms(solution_class: type, next_visit: list[int]):
    implementation = solution_class()
    return implementation.first_day_been_in_all_rooms(next_visit)


def assert_first_day_been_in_all_rooms(result: int, expected: int) -> bool:
    assert result == expected
    return True
