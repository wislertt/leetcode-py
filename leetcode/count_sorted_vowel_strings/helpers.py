def run_count_vowel_strings(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.count_vowel_strings(n)


def assert_count_vowel_strings(result: int, expected: int) -> bool:
    assert result == expected
    return True
