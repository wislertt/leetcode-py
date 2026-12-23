from collections import Counter
from itertools import pairwise


def run_reformat(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.reformat(s)


def assert_reformat(result: str, s: str, expected: str) -> bool:
    if not expected:
        assert result == ""
        return True
    assert Counter(result) == Counter(s)
    assert all(a.isdigit() != b.isdigit() for a, b in pairwise(result))
    return True
