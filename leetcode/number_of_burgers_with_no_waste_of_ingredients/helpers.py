def run_num_of_burgers(solution_class: type, tomato_slices: int, cheese_slices: int):
    implementation = solution_class()
    return implementation.num_of_burgers(tomato_slices, cheese_slices)


def assert_num_of_burgers(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
