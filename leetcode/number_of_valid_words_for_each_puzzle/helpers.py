def run_find_num_of_valid_words(solution_class: type, words: list[str], puzzles: list[str]):
    implementation = solution_class()
    return implementation.find_num_of_valid_words(words, puzzles)


def assert_find_num_of_valid_words(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
