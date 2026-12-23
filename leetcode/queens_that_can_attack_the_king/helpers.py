def run_queens_attack_the_king(solution_class: type, queens: list[list[int]], king: list[int]):
    implementation = solution_class()
    return implementation.queens_attack_the_king(queens, king)


def assert_queens_attack_the_king(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
