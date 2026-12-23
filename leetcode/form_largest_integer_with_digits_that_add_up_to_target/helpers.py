def run_largest_number(solution_class: type, cost: list[int], target: int):
    implementation = solution_class()
    return implementation.largest_number(cost, target)


def assert_largest_number(result: str, expected: str) -> bool:
    assert result == expected
    return True
