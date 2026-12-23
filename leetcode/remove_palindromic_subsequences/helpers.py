def run_remove_palindrome_sub(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.remove_palindrome_sub(s)


def assert_remove_palindrome_sub(result: int, expected: int) -> bool:
    assert result == expected
    return True
