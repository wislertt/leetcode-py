import re
from itertools import pairwise


def run_modify_string(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.modify_string(s)


def assert_modify_string(result: str, s: str) -> bool:
    # Any valid answer is accepted, so check the rules rather than one string
    assert len(result) == len(s)
    assert re.fullmatch("[a-z]+", result)
    assert all(c in ("?", r) for r, c in zip(result, s, strict=True))
    assert all(a != b for a, b in pairwise(result))
    return True
