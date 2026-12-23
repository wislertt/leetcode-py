def run_number_of_clean_rooms(solution_class: type, room: list[list[int]]):
    implementation = solution_class()
    return implementation.number_of_clean_rooms(room)


def assert_number_of_clean_rooms(result: int, expected: int) -> bool:
    assert result == expected
    return True
