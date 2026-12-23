def run_group_strings(solution_class: type, words: list[str]):
    implementation = solution_class()
    return implementation.group_strings(words)


def assert_group_strings(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
