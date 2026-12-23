def run_ways_to_distribute(solution_class: type, n: int, k: int):
    implementation = solution_class()
    return implementation.ways_to_distribute(n, k)


def assert_ways_to_distribute(result: int, expected: int) -> bool:
    assert result == expected
    return True
