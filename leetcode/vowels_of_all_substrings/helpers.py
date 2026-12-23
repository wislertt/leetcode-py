def run_count_vowels(solution_class: type, word: str):
    implementation = solution_class()
    return implementation.count_vowels(word)


def assert_count_vowels(result: int, expected: int) -> bool:
    assert result == expected
    return True
