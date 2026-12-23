def run_before_and_after_puzzles(solution_class: type, phrases: list[str]):
    implementation = solution_class()
    return implementation.before_and_after_puzzles(phrases)


def assert_before_and_after_puzzles(result: list[str], expected: list[str]) -> bool:
    assert result == expected
    return True
