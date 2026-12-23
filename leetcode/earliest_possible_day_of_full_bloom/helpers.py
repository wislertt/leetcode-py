def run_earliest_full_bloom(solution_class: type, plant_time: list[int], grow_time: list[int]):
    implementation = solution_class()
    return implementation.earliest_full_bloom(plant_time, grow_time)


def assert_earliest_full_bloom(result: int, expected: int) -> bool:
    assert result == expected
    return True
