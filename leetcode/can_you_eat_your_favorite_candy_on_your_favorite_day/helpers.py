def run_can_eat(solution_class: type, candies_count: list[int], queries: list[list[int]]):
    implementation = solution_class()
    return implementation.can_eat(candies_count, queries)


def assert_can_eat(result: list[bool], expected: list[bool]) -> bool:
    assert result == expected
    return True
