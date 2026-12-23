def run_place_word_in_crossword(solution_class: type, board: list[list[str]], word: str):
    implementation = solution_class()
    return implementation.place_word_in_crossword(board, word)


def assert_place_word_in_crossword(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
