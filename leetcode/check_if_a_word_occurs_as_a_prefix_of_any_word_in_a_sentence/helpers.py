def run_is_prefix_of_word(solution_class: type, sentence: str, search_word: str):
    implementation = solution_class()
    return implementation.is_prefix_of_word(sentence, search_word)


def assert_is_prefix_of_word(result: int, expected: int) -> bool:
    assert result == expected
    return True
