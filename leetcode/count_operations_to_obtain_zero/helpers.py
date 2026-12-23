def run_count_operations(solution_class: type, num1: int, num2: int):
    implementation = solution_class()
    return implementation.count_operations(num1, num2)


def assert_count_operations(result: int, expected: int) -> bool:
    assert result == expected
    return True
