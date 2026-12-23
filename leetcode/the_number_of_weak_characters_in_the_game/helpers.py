def run_number_of_weak_characters(solution_class: type, properties: list[list[int]]):
    implementation = solution_class()
    return implementation.number_of_weak_characters(properties)


def assert_number_of_weak_characters(result: int, expected: int) -> bool:
    assert result == expected
    return True
