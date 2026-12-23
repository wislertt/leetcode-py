def run_reinitialize_permutation(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.reinitialize_permutation(n)


def assert_reinitialize_permutation(result: int, expected: int) -> bool:
    assert result == expected
    return True
