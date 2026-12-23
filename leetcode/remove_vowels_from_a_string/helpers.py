def run_remove_vowels(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.remove_vowels(s)


def assert_remove_vowels(result: str, expected: str) -> bool:
    assert result == expected
    return True
