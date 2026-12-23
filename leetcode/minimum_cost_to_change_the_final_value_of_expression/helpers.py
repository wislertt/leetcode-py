def run_min_operations_to_flip(solution_class: type, expression: str):
    implementation = solution_class()
    return implementation.min_operations_to_flip(expression)


def assert_min_operations_to_flip(result: int, expected: int) -> bool:
    assert result == expected
    return True
