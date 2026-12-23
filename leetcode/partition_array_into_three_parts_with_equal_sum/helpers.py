def run_can_three_parts_equal_sum(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.can_three_parts_equal_sum(arr)


def assert_can_three_parts_equal_sum(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
