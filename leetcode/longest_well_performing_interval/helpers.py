def run_longest_wpi(solution_class: type, hours: list[int]):
    implementation = solution_class()
    return implementation.longest_wpi(hours)


def assert_longest_wpi(result: int, expected: int) -> bool:
    assert result == expected
    return True
