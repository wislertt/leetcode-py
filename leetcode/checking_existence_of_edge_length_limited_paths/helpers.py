def run_distance_limited_paths_exist(
    solution_class: type, n: int, edge_list: list[list[int]], queries: list[list[int]]
):
    implementation = solution_class()
    return implementation.distance_limited_paths_exist(n, edge_list, queries)


def assert_distance_limited_paths_exist(result: list[bool], expected: list[bool]) -> bool:
    assert result == expected
    return True
