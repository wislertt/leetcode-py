def run_count_vowel_substrings(solution_class: type, word: str):
    implementation = solution_class()
    return implementation.count_vowel_substrings(word)


def assert_count_vowel_substrings(result: int, expected: int) -> bool:
    assert result == expected
    return True
