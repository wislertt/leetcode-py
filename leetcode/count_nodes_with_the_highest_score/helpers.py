def run_count_highest_score_nodes(solution_class: type, parents: list[int]):
    implementation = solution_class()
    return implementation.count_highest_score_nodes(parents)


def assert_count_highest_score_nodes(result: int, expected: int) -> bool:
    assert result == expected
    return True
