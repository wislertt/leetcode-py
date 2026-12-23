def run_count_combinations(solution_class: type, pieces: list[str], positions: list[list[int]]):
    implementation = solution_class()
    return implementation.count_combinations(pieces, positions)


def assert_count_combinations(result: int, expected: int) -> bool:
    assert result == expected
    return True
