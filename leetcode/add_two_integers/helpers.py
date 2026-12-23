def run_sum(solution_class: type, num1: int, num2: int):
    implementation = solution_class()
    return implementation.sum(num1, num2)


def assert_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
