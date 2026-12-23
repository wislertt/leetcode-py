def run_number_of_sets(solution_class: type, n: int, k: int):
    implementation = solution_class()
    return implementation.number_of_sets(n, k)


def assert_number_of_sets(result: int, expected: int) -> bool:
    assert result == expected
    return True
