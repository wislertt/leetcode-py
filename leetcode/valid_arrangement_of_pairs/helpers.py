from itertools import pairwise


def run_valid_arrangement(solution_class: type, pairs: list[list[int]]):
    implementation = solution_class()
    return implementation.valid_arrangement(pairs)


def assert_valid_arrangement(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert sorted(result) == sorted(expected)
    assert all(a[1] == b[0] for a, b in pairwise(result))
    return True
