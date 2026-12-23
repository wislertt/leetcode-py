def run_maximum_score(solution_class: type, scores: list[int], edges: list[list[int]]):
    implementation = solution_class()
    return implementation.maximum_score(scores, edges)


def assert_maximum_score(result: int, expected: int) -> bool:
    assert result == expected
    return True
