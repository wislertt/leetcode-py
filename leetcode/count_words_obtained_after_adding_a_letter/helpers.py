def run_word_count(solution_class: type, start_words: list[str], target_words: list[str]):
    implementation = solution_class()
    return implementation.word_count(start_words, target_words)


def assert_word_count(result: int, expected: int) -> bool:
    assert result == expected
    return True
