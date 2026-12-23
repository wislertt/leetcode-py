def run_is_sum_equal(solution_class: type, first_word: str, second_word: str, target_word: str):
    implementation = solution_class()
    return implementation.is_sum_equal(first_word, second_word, target_word)


def assert_is_sum_equal(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
