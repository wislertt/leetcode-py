def run_index_pairs(solution_class: type, text: str, words: list[str]):
    implementation = solution_class()
    return implementation.index_pairs(text, words)


def assert_index_pairs(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert result == expected
    return True
