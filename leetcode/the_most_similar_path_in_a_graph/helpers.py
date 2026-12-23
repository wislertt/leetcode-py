from itertools import pairwise


def run_most_similar(
    solution_class: type, n: int, roads: list[list[int]], names: list[str], target_path: list[str]
):
    implementation = solution_class()
    return implementation.most_similar(n, roads, names, target_path)


def assert_most_similar(
    result: list[int],
    n: int,
    roads: list[list[int]],
    names: list[str],
    target_path: list[str],
    expected: list[int],
) -> bool:
    # Any path with the minimum edit distance is accepted
    assert len(result) == len(target_path)
    assert all(0 <= city < n for city in result)
    edges = {(a, b) for a, b in roads} | {(b, a) for a, b in roads}
    assert all(step in edges for step in pairwise(result))
    got = sum(names[c] != t for c, t in zip(result, target_path, strict=True))
    best = sum(names[c] != t for c, t in zip(expected, target_path, strict=True))
    assert got == best
    return True
