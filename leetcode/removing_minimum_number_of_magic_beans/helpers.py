def run_minimum_removal(solution_class: type, beans: list[int]):
    implementation = solution_class()
    return implementation.minimum_removal(beans)


def assert_minimum_removal(result: int, expected: int) -> bool:
    assert result == expected
    return True
