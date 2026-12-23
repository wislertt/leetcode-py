def run_highest_ranked_k_items(
    solution_class: type, grid: list[list[int]], pricing: list[int], start: list[int], k: int
):
    implementation = solution_class()
    return implementation.highest_ranked_k_items(grid, pricing, start, k)


def assert_highest_ranked_k_items(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert result == expected
    return True
