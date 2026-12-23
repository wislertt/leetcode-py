def run_final_value_after_operations(solution_class: type, operations: list[str]):
    implementation = solution_class()
    return implementation.final_value_after_operations(operations)


def assert_final_value_after_operations(result: int, expected: int) -> bool:
    assert result == expected
    return True
