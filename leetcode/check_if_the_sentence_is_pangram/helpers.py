def run_check_if_pangram(solution_class: type, sentence: str):
    implementation = solution_class()
    return implementation.check_if_pangram(sentence)


def assert_check_if_pangram(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
