def run_min_moves_to_make_palindrome(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.min_moves_to_make_palindrome(s)


def assert_min_moves_to_make_palindrome(result: int, expected: int) -> bool:
    assert result == expected
    return True
