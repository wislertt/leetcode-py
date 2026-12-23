def run_min_cost(
    solution_class: type, max_time: int, edges: list[list[int]], passing_fees: list[int]
):
    implementation = solution_class()
    return implementation.min_cost(max_time, edges, passing_fees)


def assert_min_cost(result: int, expected: int) -> bool:
    assert result == expected
    return True
