def run_average_height_of_buildings(solution_class: type, buildings: list[list[int]]):
    implementation = solution_class()
    return implementation.average_height_of_buildings(buildings)


def assert_average_height_of_buildings(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
