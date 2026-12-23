def run_minimum_perimeter(solution_class: type, needed_apples: int):
    implementation = solution_class()
    return implementation.minimum_perimeter(needed_apples)


def assert_minimum_perimeter(result: int, expected: int) -> bool:
    assert result == expected
    return True
