def run_maximum_units(solution_class: type, box_types: list[list[int]], truck_size: int):
    implementation = solution_class()
    return implementation.maximum_units(box_types, truck_size)


def assert_maximum_units(result: int, expected: int) -> bool:
    assert result == expected
    return True
