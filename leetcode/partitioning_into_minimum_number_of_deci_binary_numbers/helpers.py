def run_min_partitions(solution_class: type, n: str):
    implementation = solution_class()
    return implementation.min_partitions(n)


def assert_min_partitions(result: int, expected: int) -> bool:
    assert result == expected
    return True
