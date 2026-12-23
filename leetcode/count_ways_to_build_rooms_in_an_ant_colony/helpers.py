def run_ways_to_build_rooms(solution_class: type, prev_room: list[int]):
    implementation = solution_class()
    return implementation.ways_to_build_rooms(prev_room)


def assert_ways_to_build_rooms(result: int, expected: int) -> bool:
    assert result == expected
    return True
