def run_create_sorted_array(solution_class: type, instructions: list[int]):
    implementation = solution_class()
    return implementation.create_sorted_array(instructions)


def assert_create_sorted_array(result: int, expected: int) -> bool:
    assert result == expected
    return True
