from collections import Counter


def run_generate_the_string(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.generate_the_string(n)


def assert_generate_the_string(result: str, expected: str) -> bool:
    # Any valid string is accepted: right length, lowercase letters, odd counts
    assert len(result) == len(expected)
    assert result.isascii() and result.isalpha() and result.islower()
    assert all(count % 2 == 1 for count in Counter(result).values())
    return True
