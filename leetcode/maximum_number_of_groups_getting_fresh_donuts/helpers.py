def run_max_happy_groups(solution_class: type, batch_size: int, groups: list[int]):
    implementation = solution_class()
    return implementation.max_happy_groups(batch_size, groups)


def assert_max_happy_groups(result: int, expected: int) -> bool:
    assert result == expected
    return True
