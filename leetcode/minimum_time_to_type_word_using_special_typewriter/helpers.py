def run_min_time_to_type(solution_class: type, word: str):
    implementation = solution_class()
    return implementation.min_time_to_type(word)


def assert_min_time_to_type(result: int, expected: int) -> bool:
    assert result == expected
    return True
