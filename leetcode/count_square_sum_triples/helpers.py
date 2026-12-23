def run_count_triples(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.count_triples(n)


def assert_count_triples(result: int, expected: int) -> bool:
    assert result == expected
    return True
