def run_eaten_apples(solution_class: type, apples: list[int], days: list[int]):
    implementation = solution_class()
    return implementation.eaten_apples(apples, days)


def assert_eaten_apples(result: int, expected: int) -> bool:
    assert result == expected
    return True
