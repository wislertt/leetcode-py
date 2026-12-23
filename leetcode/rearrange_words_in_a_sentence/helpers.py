def run_arrange_words(solution_class: type, text: str):
    implementation = solution_class()
    return implementation.arrange_words(text)


def assert_arrange_words(result: str, expected: str) -> bool:
    assert result == expected
    return True
