def run_num_ways(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.num_ways(s)


def assert_num_ways(result: int, expected: int) -> bool:
    assert result == expected
    return True
