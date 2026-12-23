def run_longest_palindrome(solution_class: type, words: list[str]):
    implementation = solution_class()
    return implementation.longest_palindrome(words)


def assert_longest_palindrome(result: int, expected: int) -> bool:
    assert result == expected
    return True
