def run_longest_repeating(
    solution_class: type, s: str, query_characters: str, query_indices: list[int]
):
    implementation = solution_class()
    return implementation.longest_repeating(s, query_characters, query_indices)


def assert_longest_repeating(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
