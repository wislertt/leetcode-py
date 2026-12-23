def run_num_of_arrays(solution_class: type, n: int, m: int, k: int):
    implementation = solution_class()
    return implementation.num_of_arrays(n, m, k)


def assert_num_of_arrays(result: int, expected: int) -> bool:
    assert result == expected
    return True
