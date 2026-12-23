def run_number_of_ways(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.number_of_ways(s)


def assert_number_of_ways(result: int, expected: int) -> bool:
    assert result == expected
    return True
