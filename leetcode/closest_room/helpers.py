def run_closest_room(solution_class: type, rooms: list[list[int]], queries: list[list[int]]):
    implementation = solution_class()
    return implementation.closest_room(rooms, queries)


def assert_closest_room(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
