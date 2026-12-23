def run_check_ways(solution_class: type, pairs: list[list[int]]):
    implementation = solution_class()
    return implementation.check_ways(pairs)


def assert_check_ways(result: int, expected: int) -> bool:
    assert result == expected
    return True
