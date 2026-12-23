def run_break_palindrome(solution_class: type, palindrome: str):
    implementation = solution_class()
    return implementation.break_palindrome(palindrome)


def assert_break_palindrome(result: str, expected: str) -> bool:
    assert result == expected
    return True
