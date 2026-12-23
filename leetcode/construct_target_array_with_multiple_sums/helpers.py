def run_is_possible(solution_class: type, target: list[int]):
    implementation = solution_class()
    return implementation.is_possible(target)


def assert_is_possible(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
