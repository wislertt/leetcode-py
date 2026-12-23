def run_connect_two_groups(solution_class: type, cost: list[list[int]]):
    implementation = solution_class()
    return implementation.connect_two_groups(cost)


def assert_connect_two_groups(result: int, expected: int) -> bool:
    assert result == expected
    return True
