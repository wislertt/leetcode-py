def run_find_winners(solution_class: type, matches: list[list[int]]):
    implementation = solution_class()
    return implementation.find_winners(matches)


def assert_find_winners(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert result == expected
    return True
