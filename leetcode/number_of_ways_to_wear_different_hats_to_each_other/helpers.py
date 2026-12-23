def run_number_ways(solution_class: type, hats: list[list[int]]):
    implementation = solution_class()
    return implementation.number_ways(hats)


def assert_number_ways(result: int, expected: int) -> bool:
    assert result == expected
    return True
