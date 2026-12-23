def run_ways_to_fill_array(solution_class: type, queries: list[list[int]]):
    implementation = solution_class()
    return implementation.ways_to_fill_array(queries)


def assert_ways_to_fill_array(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
