def run_shortest_distance_color(solution_class: type, colors: list[int], queries: list[list[int]]):
    implementation = solution_class()
    return implementation.shortest_distance_color(colors, queries)


def assert_shortest_distance_color(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
