def run_next_palindrome(solution_class: type, num: str):
    implementation = solution_class()
    return implementation.next_palindrome(num)


def assert_next_palindrome(result: str, expected: str) -> bool:
    assert result == expected
    return True
