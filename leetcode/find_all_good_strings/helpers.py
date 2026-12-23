def run_find_good_strings(solution_class: type, n: int, s1: str, s2: str, evil: str):
    implementation = solution_class()
    return implementation.find_good_strings(n, s1, s2, evil)


def assert_find_good_strings(result: int, expected: int) -> bool:
    assert result == expected
    return True
