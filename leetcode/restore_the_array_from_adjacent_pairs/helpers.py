from itertools import pairwise


def run_restore_array(solution_class: type, adjacent_pairs: list[list[int]]):
    implementation = solution_class()
    return implementation.restore_array(adjacent_pairs)


def assert_restore_array(result: list[int], expected: list[int]) -> bool:
    # Either direction is accepted: same length and same set of adjacent pairs
    assert len(result) == len(expected)
    result_pairs = {frozenset(pair) for pair in pairwise(result)}
    assert result_pairs == {frozenset(pair) for pair in pairwise(expected)}
    return True
