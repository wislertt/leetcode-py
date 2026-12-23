def run_can_be_typed_words(solution_class: type, text: str, broken_letters: str):
    implementation = solution_class()
    return implementation.can_be_typed_words(text, broken_letters)


def assert_can_be_typed_words(result: int, expected: int) -> bool:
    assert result == expected
    return True
