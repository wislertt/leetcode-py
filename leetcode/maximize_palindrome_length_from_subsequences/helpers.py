def run_longest_palindrome(solution_class: type, word1: str, word2: str):
    implementation = solution_class()
    return implementation.longest_palindrome(word1, word2)


def assert_longest_palindrome(result: int, expected: int) -> bool:
    assert result == expected
    return True
