def run_max_satisfaction(solution_class: type, satisfaction: list[int]):
    implementation = solution_class()
    return implementation.max_satisfaction(satisfaction)


def assert_max_satisfaction(result: int, expected: int) -> bool:
    assert result == expected
    return True
