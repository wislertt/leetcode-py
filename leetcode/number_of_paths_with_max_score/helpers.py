def run_paths_with_max_score(solution_class: type, board: list[str]):
    implementation = solution_class()
    return implementation.paths_with_max_score(board)


def assert_paths_with_max_score(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
