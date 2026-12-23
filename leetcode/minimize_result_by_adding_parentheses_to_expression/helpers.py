import re


def evaluate(parenthesized: str) -> int:
    match = re.fullmatch(r"(\d*)\((\d+)\+(\d+)\)(\d*)", parenthesized, flags=re.ASCII)
    assert match is not None
    before, left, right, after = match.groups()
    return int(before or 1) * (int(left) + int(right)) * int(after or 1)


def run_minimize_result(solution_class: type, expression: str):
    implementation = solution_class()
    return implementation.minimize_result(expression)


def assert_minimize_result(result: str, expected: str) -> bool:
    assert result.replace("(", "").replace(")", "") == expected.replace("(", "").replace(")", "")
    assert evaluate(result) == evaluate(expected)
    return True
