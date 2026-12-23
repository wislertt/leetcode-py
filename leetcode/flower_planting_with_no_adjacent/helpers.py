def run_garden_no_adj(solution_class: type, n: int, paths: list[list[int]]):
    implementation = solution_class()
    return implementation.garden_no_adj(n, paths)


def assert_garden_no_adj(result: list[int], expected: list[int], paths: list[list[int]]) -> bool:
    # Any valid planting passes, so expected only fixes the length
    assert len(result) == len(expected)
    assert all(flower in (1, 2, 3, 4) for flower in result)
    assert all(result[x - 1] != result[y - 1] for x, y in paths)
    return True
