def run_number_of_unique_good_subsequences(solution_class: type, binary: str):
    implementation = solution_class()
    return implementation.number_of_unique_good_subsequences(binary)


def assert_number_of_unique_good_subsequences(result: int, expected: int) -> bool:
    assert result == expected
    return True
