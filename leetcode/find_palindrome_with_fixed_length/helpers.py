def run_kth_palindrome(solution_class: type, queries: list[int], int_length: int):
    implementation = solution_class()
    return implementation.kth_palindrome(queries, int_length)


def assert_kth_palindrome(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
