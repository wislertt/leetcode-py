def run_smallest_equivalent_string(solution_class: type, s1: str, s2: str, base_str: str):
    implementation = solution_class()
    return implementation.smallest_equivalent_string(s1, s2, base_str)


def assert_smallest_equivalent_string(result: str, expected: str) -> bool:
    assert result == expected
    return True
