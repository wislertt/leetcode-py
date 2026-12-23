def run_watering_plants(solution_class: type, plants: list[int], capacity: int):
    implementation = solution_class()
    return implementation.watering_plants(plants, capacity)


def assert_watering_plants(result: int, expected: int) -> bool:
    assert result == expected
    return True
