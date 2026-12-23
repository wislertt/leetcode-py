def run_num_equiv_domino_pairs(solution_class: type, dominoes: list[list[int]]):
    implementation = solution_class()
    return implementation.num_equiv_domino_pairs(dominoes)


def assert_num_equiv_domino_pairs(result: int, expected: int) -> bool:
    assert result == expected
    return True
