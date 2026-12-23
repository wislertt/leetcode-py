import math


def run_outer_trees(solution_class: type, trees: list[list[int]]):
    implementation = solution_class()
    return implementation.outer_trees(trees)


def assert_outer_trees(result: list[float], expected: list[float]) -> bool:
    assert len(result) == len(expected)
    for got, want in zip(result, expected, strict=True):
        assert math.isclose(got, want, rel_tol=0, abs_tol=1e-5), (result, expected)
    return True
