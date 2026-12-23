def run_get_max_grid_happiness(
    solution_class: type, m: int, n: int, introverts_count: int, extroverts_count: int
):
    implementation = solution_class()
    return implementation.get_max_grid_happiness(m, n, introverts_count, extroverts_count)


def assert_get_max_grid_happiness(result: int, expected: int) -> bool:
    assert result == expected
    return True
