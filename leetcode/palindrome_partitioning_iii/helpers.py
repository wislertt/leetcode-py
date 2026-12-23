def run_palindrome_partition(solution_class: type, s: str, k: int):
    implementation = solution_class()
    return implementation.palindrome_partition(s, k)


def assert_palindrome_partition(result: int, expected: int) -> bool:
    assert result == expected
    return True
