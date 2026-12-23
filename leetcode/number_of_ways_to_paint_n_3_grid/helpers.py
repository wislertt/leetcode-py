def run_num_of_ways(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.num_of_ways(n)


def assert_num_of_ways(result: int, expected: int) -> bool:
    assert result == expected
    return True
