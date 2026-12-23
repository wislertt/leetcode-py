def run_most_words_found(solution_class: type, sentences: list[str]):
    implementation = solution_class()
    return implementation.most_words_found(sentences)


def assert_most_words_found(result: int, expected: int) -> bool:
    assert result == expected
    return True
