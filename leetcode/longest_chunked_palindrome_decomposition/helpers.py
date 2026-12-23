def run_longest_decomposition(solution_class: type, text: str):
    implementation = solution_class()
    return implementation.longest_decomposition(text)


def assert_longest_decomposition(result: int, expected: int) -> bool:
    assert result == expected
    return True
