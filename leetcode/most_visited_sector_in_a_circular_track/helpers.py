def run_most_visited(solution_class: type, n: int, rounds: list[int]):
    implementation = solution_class()
    return implementation.most_visited(n, rounds)


def assert_most_visited(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
