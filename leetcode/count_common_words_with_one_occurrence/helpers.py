def run_count_words(solution_class: type, words1: list[str], words2: list[str]):
    implementation = solution_class()
    return implementation.count_words(words1, words2)


def assert_count_words(result: int, expected: int) -> bool:
    assert result == expected
    return True
