def run_max_genetic_difference(solution_class: type, parents: list[int], queries: list[list[int]]):
    implementation = solution_class()
    return implementation.max_genetic_difference(parents, queries)


def assert_max_genetic_difference(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
