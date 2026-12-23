def run_count_valid_words(solution_class: type, sentence: str):
    implementation = solution_class()
    return implementation.count_valid_words(sentence)


def assert_count_valid_words(result: int, expected: int) -> bool:
    assert result == expected
    return True
