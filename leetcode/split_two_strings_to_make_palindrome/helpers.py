def run_check_palindrome_formation(solution_class: type, a: str, b: str):
    implementation = solution_class()
    return implementation.check_palindrome_formation(a, b)


def assert_check_palindrome_formation(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
