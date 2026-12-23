def run_find_even_numbers(solution_class: type, digits: list[int]):
    implementation = solution_class()
    return implementation.find_even_numbers(digits)


def assert_find_even_numbers(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
