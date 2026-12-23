def run_distance_between_bus_stops(
    solution_class: type, distance: list[int], start: int, destination: int
):
    implementation = solution_class()
    return implementation.distance_between_bus_stops(distance, start, destination)


def assert_distance_between_bus_stops(result: int, expected: int) -> bool:
    assert result == expected
    return True
