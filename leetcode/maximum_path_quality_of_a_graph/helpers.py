def run_maximal_path_quality(
    solution_class: type, values: list[int], edges: list[list[int]], max_time: int
):
    implementation = solution_class()
    return implementation.maximal_path_quality(values, edges, max_time)


def assert_maximal_path_quality(result: int, expected: int) -> bool:
    assert result == expected
    return True
